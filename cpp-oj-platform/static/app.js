/* CPP-OJ 前端：原生 JS，无构建依赖，专为半屏阅读优化 */

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

const VERDICT_TEXT = {
  AC: "通过",
  WA: "答案错误",
  TLE: "超出时间限制",
  RE: "运行错误",
  CE: "编译错误",
  RULE: "规范不符",
  OLE: "输出超限",
  OK: "运行成功",
  SKIP: "未运行",
};

const state = {
  chapters: [],
  progress: { accepted: {}, attempts: {}, history: [] },
  compiler: "",
  filter: "all",
  search: "",
  collapsed: {},
  view: "home", // home | notes | problem
  chapterKey: null,
  slug: null,
  problem: null,
  submissions: [],
  tab: "statement", // statement | code | result | history
  busy: false,
  lastResult: null,
  lastRun: null,
  draftTimer: null,
};

/* ------------------------------------------------------------------ */
/* 基础工具                                                            */
/* ------------------------------------------------------------------ */

async function api(path, options = {}) {
  const opts = { headers: { "Content-Type": "application/json" }, ...options };
  let res;
  try {
    res = await fetch(path, opts);
  } catch (_) {
    throw new Error("无法连接判题服务器，请确认 python oj.py 仍在运行");
  }
  const data = await res.json().catch(() => ({ ok: false, error: "服务器返回了非 JSON 内容" }));
  if (!res.ok || data.ok === false) {
    throw new Error(data.error || `请求失败（HTTP ${res.status}）`);
  }
  return data;
}

function escapeHtml(text) {
  return String(text ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function toast(message, isError = false) {
  const el = $("#toast");
  el.textContent = message;
  el.className = "toast show" + (isError ? " error" : "");
  clearTimeout(el._timer);
  el._timer = setTimeout(() => { el.className = "toast"; }, 2600);
}

function saveDraft(slug, code) {
  try { localStorage.setItem(`cppoj:code:v2:${slug}`, code); } catch (_) { /* ignore */ }
}

function loadDraft(slug) {
  try { return localStorage.getItem(`cppoj:code:v2:${slug}`); } catch (_) { return null; }
}

function shortCode(slug) {
  const m = /^([a-z]\d+)-/i.exec(slug);
  return m ? m[1] : slug.slice(0, 4);
}

function difficultyStars(n) {
  return "★".repeat(n) + "☆".repeat(Math.max(0, 5 - n));
}

function isWideSplit() {
  return window.innerWidth >= 1500;
}

/* ------------------------------------------------------------------ */
/* Markdown 渲染（含简单 LaTeX 与章节 TOC 提取）                          */
/* ------------------------------------------------------------------ */

const MATH_MAP = {
  le: "≤", leq: "≤", ge: "≥", geq: "≥", ne: "≠", neq: "≠",
  times: "×", cdot: "·", pm: "±", mp: "∓", infty: "∞",
  to: "→", rightarrow: "→", Rightarrow: "⇒", leftarrow: "←",
  approx: "≈", equiv: "≡", ldots: "…", cdots: "…", dots: "…",
  bmod: "mod", mod: "mod", quad: " ", qquad: "  ",
  log: "log", ln: "ln", sin: "sin", cos: "cos", tan: "tan", sqrt: "√",
  max: "max", min: "min", sum: "∑", prod: "∏", pi: "π", alpha: "α", beta: "β", theta: "θ",
  lfloor: "⌊", rfloor: "⌋", lceil: "⌈", rceil: "⌉",
};

function mathHtml(expr) {
  let s = escapeHtml(expr);
  s = s.replace(/\\(?:text|mathrm|operatorname)\{([^{}]*)\}/g, '<span class="math-text">$1</span>');
  s = s.replace(/\\frac\{([^{}]*)\}\{([^{}]*)\}/g,
    '<span class="math-frac"><span class="mf-num">$1</span><span class="mf-den">$2</span></span>');
  s = s.replace(/\\sqrt\{([^{}]*)\}/g, '√<span class="math-sqrt">$1</span>');
  s = s.replace(/\\([a-zA-Z]+)/g, (m, name) => (name in MATH_MAP ? MATH_MAP[name] : m));
  s = s.replace(/\\[,;: ]/g, " ");
  s = s.replace(/\^\{([^{}]*)\}/g, "<sup>$1</sup>").replace(/\^(\w)/g, "<sup>$1</sup>");
  s = s.replace(/_\{([^{}]*)\}/g, "<sub>$1</sub>").replace(/_(\w)/g, "<sub>$1</sub>");
  return `<span class="math">${s}</span>`;
}

function inlineMd(text) {
  const tokens = [];
  let html = String(text ?? "");
  html = html.replace(/`([^`]+)`/g, (m, code) => {
    tokens.push(`<code>${escapeHtml(code)}</code>`);
    return `\u0001${tokens.length - 1}\u0002`;
  });
  html = html.replace(/\$([^$]+)\$/g, (m, expr) => {
    tokens.push(mathHtml(expr));
    return `\u0001${tokens.length - 1}\u0002`;
  });
  html = escapeHtml(html);
  html = html.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  html = html.replace(/(^|[^*])\*([^*\n]+)\*/g, "$1<em>$2</em>");
  html = html.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g,
    '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>');
  html = html.replace(/\u0001(\d+)\u0002/g, (m, idx) => tokens[Number(idx)]);
  return html;
}

function splitRow(line) {
  let s = line.trim();
  if (s.startsWith("|")) s = s.slice(1);
  if (s.endsWith("|")) s = s.slice(0, -1);
  return s.split("|").map((c) => c.trim());
}

function md(src, tocOut = null) {
  const lines = String(src ?? "").replace(/\r\n/g, "\n").split("\n");
  const out = [];
  let i = 0;
  let secIdx = 0;
  const isTableSep = (line) => /^\s*\|?[\s:|-]+\|[\s:|-]*\|?\s*$/.test(line) && line.includes("-");

  while (i < lines.length) {
    const line = lines[i];

    if (/^\s*```/.test(line)) {
      const lang = line.replace(/^\s*```/, "").trim();
      const buf = [];
      i++;
      while (i < lines.length && !/^\s*```/.test(lines[i])) { buf.push(lines[i]); i++; }
      i++;
      out.push(`<pre><code class="lang-${escapeHtml(lang)}">${escapeHtml(buf.join("\n"))}</code></pre>`);
      continue;
    }

    const heading = /^(#{1,6})\s+(.*)$/.exec(line);
    if (heading) {
      const level = Math.min(6, heading[1].length);
      const rawTitle = heading[2].trim();
      if (level === 2 && tocOut) {
        const id = `sec-${secIdx++}`;
        tocOut.push({ id, title: rawTitle.replace(/`/g, "") });
        out.push(`<h2 id="${id}">${inlineMd(rawTitle)}</h2>`);
      } else {
        out.push(`<h${level}>${inlineMd(rawTitle)}</h${level}>`);
      }
      i++;
      continue;
    }

    const displayMath = /^\s*\$\$(.+?)\$\$\s*$/.exec(line);
    if (displayMath) {
      out.push(`<div class="math-block">${mathHtml(displayMath[1])}</div>`);
      i++;
      continue;
    }

    if (/^\s*(-{3,}|\*{3,})\s*$/.test(line)) { out.push("<hr>"); i++; continue; }

    if (line.includes("|") && i + 1 < lines.length && isTableSep(lines[i + 1])) {
      const header = splitRow(line);
      i += 2;
      const rows = [];
      while (i < lines.length && lines[i].includes("|") && lines[i].trim() !== "") {
        rows.push(splitRow(lines[i]));
        i++;
      }
      out.push("<table><thead><tr>"
        + header.map((c) => `<th>${inlineMd(c)}</th>`).join("")
        + "</tr></thead><tbody>"
        + rows.map((r) => "<tr>" + r.map((c) => `<td>${inlineMd(c)}</td>`).join("") + "</tr>").join("")
        + "</tbody></table>");
      continue;
    }

    if (/^\s*>\s?/.test(line)) {
      const buf = [];
      while (i < lines.length && /^\s*>\s?/.test(lines[i])) {
        buf.push(lines[i].replace(/^\s*>\s?/, ""));
        i++;
      }
      out.push(`<blockquote>${md(buf.join("\n"))}</blockquote>`);
      continue;
    }

    if (/^\s*([-*+]|\d+\.)\s+/.test(line)) {
      const ordered = /^\s*\d+\.\s+/.test(line);
      const items = [];
      while (i < lines.length && /^\s*([-*+]|\d+\.)\s+/.test(lines[i])) {
        items.push(lines[i].replace(/^\s*([-*+]|\d+\.)\s+/, ""));
        i++;
        while (i < lines.length && /^\s{2,}\S/.test(lines[i]) && !/^\s*([-*+]|\d+\.)\s+/.test(lines[i])) {
          items[items.length - 1] += " " + lines[i].trim();
          i++;
        }
      }
      const tag = ordered ? "ol" : "ul";
      out.push(`<${tag}>` + items.map((it) => `<li>${inlineMd(it)}</li>`).join("") + `</${tag}>`);
      continue;
    }

    if (line.trim() === "") { i++; continue; }

    const buf = [];
    while (i < lines.length && lines[i].trim() !== ""
      && !/^\s*(#{1,6}\s|```|>\s?|([-*+]|\d+\.)\s)/.test(lines[i])
      && !(lines[i].includes("|") && i + 1 < lines.length && isTableSep(lines[i + 1]))) {
      buf.push(lines[i]);
      i++;
    }
    if (buf.length) out.push(`<p>${inlineMd(buf.join("\n"))}</p>`);
  }
  return out.join("\n");
}

/* ------------------------------------------------------------------ */
/* 进度统计与抽屉导航                                                   */
/* ------------------------------------------------------------------ */

function allProblemsFlat() {
  const list = [];
  for (const ch of state.chapters) {
    for (const p of ch.problems) list.push(p);
  }
  return list;
}

function statusOf(slug) {
  if (state.progress.accepted && state.progress.accepted[slug]) return "done";
  if (state.progress.attempts && state.progress.attempts[slug]) return "tried";
  return "todo";
}

function doneInChapter(ch) {
  return ch.problems.filter((p) => statusOf(p.slug) === "done").length;
}

function renderTopProgress() {
  const all = allProblemsFlat();
  const done = all.filter((p) => statusOf(p.slug) === "done").length;
  $("#topProgress").textContent = `已通过 ${done} / ${all.length}`;
  $("#compilerInfo").textContent = state.compiler ? `判题机：${state.compiler}` : "判题机：未找到 g++";
}

function openDrawer() {
  $("#drawer").classList.add("open");
  $("#drawerBackdrop").classList.add("open");
}

function closeDrawer() {
  $("#drawer").classList.remove("open");
  $("#drawerBackdrop").classList.remove("open");
}

function renderDrawer() {
  const q = state.search.trim().toLowerCase();
  const container = $("#chapterList");
  const parts = [];

  for (const ch of state.chapters) {
    const filtered = ch.problems.filter((p) => {
      const st = statusOf(p.slug);
      if (state.filter === "done" && st !== "done") return false;
      if (state.filter === "todo" && st === "done") return false;
      if (q) {
        const hay = `${p.slug} ${p.title} ${(p.tags || []).join(" ")} ${ch.name}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    if (q && filtered.length === 0) continue;

    const done = doneInChapter(ch);
    const collapsed = !q && !!state.collapsed[ch.key];
    const notesActive = state.view === "notes" && state.chapterKey === ch.key;

    parts.push(`
      <div class="ch-group ${collapsed ? "collapsed" : ""}" data-ch="${escapeHtml(ch.key)}">
        <div class="ch-head" data-toggle-ch="${escapeHtml(ch.key)}">
          <div class="ch-title-wrap">
            <span class="ch-arrow">▾</span>
            <span class="ch-name" title="${escapeHtml(ch.name)}">${escapeHtml(ch.name)}</span>
          </div>
          <span class="ch-count">${done}/${ch.count}</span>
        </div>
        <div class="ch-body">
          ${ch.has_notes ? `
            <button class="ch-notes-btn ${notesActive ? "active" : ""}" data-open-notes="${escapeHtml(ch.key)}">
              📘 知识点总结
            </button>` : ""}
          ${filtered.map((p) => {
            const st = statusOf(p.slug);
            const active = state.view === "problem" && state.slug === p.slug;
            return `
              <a class="prob-row ${active ? "active" : ""}" href="#/p/${encodeURIComponent(p.slug)}" data-close-drawer="1">
                <span class="status-dot ${st === "done" ? "done" : st === "tried" ? "tried" : ""}"></span>
                <span class="prob-code">${escapeHtml(shortCode(p.slug))}</span>
                <span class="prob-name" title="${escapeHtml(p.title)}">${escapeHtml(p.title)}</span>
                ${p.mode === "function" ? '<span class="fn-mini">函数</span>' : ""}
                <span class="prob-stars">${"★".repeat(p.difficulty)}</span>
              </a>`;
          }).join("")}
        </div>
      </div>
    `);
  }

  container.innerHTML = parts.length ? parts.join("") : '<div class="loading-box">没有匹配的题目</div>';

  $$("[data-toggle-ch]", container).forEach((el) => {
    el.addEventListener("click", () => {
      const key = el.dataset.toggleCh;
      state.collapsed[key] = !state.collapsed[key];
      el.closest(".ch-group").classList.toggle("collapsed", !!state.collapsed[key]);
    });
  });

  $$("[data-open-notes]", container).forEach((el) => {
    el.addEventListener("click", () => {
      closeDrawer();
      location.hash = `#/notes/${encodeURIComponent(el.dataset.openNotes)}`;
    });
  });

  $$("[data-close-drawer]", container).forEach((el) => {
    el.addEventListener("click", () => closeDrawer());
  });
}

/* ------------------------------------------------------------------ */
/* 视图 1：学习路线首页                                                 */
/* ------------------------------------------------------------------ */

function renderHome() {
  state.view = "home";
  state.chapterKey = null;
  state.slug = null;
  const main = $("#main");
  main.classList.remove("wide-problem");

  const all = allProblemsFlat();
  const done = all.filter((p) => statusOf(p.slug) === "done").length;
  const pct = all.length ? Math.round((done / all.length) * 100) : 0;

  main.innerHTML = `
    <section class="hero">
      <div class="hero-badge">C → C++ 阶梯过渡训练</div>
      <h2>学习路线</h2>
      <p>面向已有 C 语言基础的过渡题库，聚焦 C 与 C++ 的核心差异（引用、const、new/delete、类与封装、继承多态、STL 迭代器、智能指针与移动语义）。
         建议节奏：<strong>先读本章知识点总结 → 再按顺序做题</strong>。</p>
      <div style="display:flex;justify-content:space-between;font-size:13px;margin-bottom:6px;">
        <span>总体进度</span>
        <strong>${done} / ${all.length} 题（${pct}%）</strong>
      </div>
      <div class="progress-track"><div class="progress-fill" style="width:${pct}%"></div></div>
    </section>

    <section class="roadmap-grid">
      ${state.chapters.map((ch, idx) => {
        const chDone = doneInChapter(ch);
        const chPct = ch.count ? Math.round((chDone / ch.count) * 100) : 0;
        const nextProb = ch.problems.find((p) => statusOf(p.slug) !== "done") || ch.problems[0];
        const num = String(idx + 1).padStart(2, "0");
        return `
          <article class="ch-card">
            <div class="ch-card-top">
              <h3><span class="ch-num">${num}</span>${escapeHtml(ch.name)}</h3>
              <span class="ch-card-stat">${chDone} / ${ch.count}</span>
            </div>
            <p class="ch-card-desc">${escapeHtml(ch.desc)}</p>
            <div class="progress-track"><div class="progress-fill" style="width:${chPct}%"></div></div>
            <div class="ch-card-actions">
              ${ch.has_notes ? `<a class="btn accent sm" href="#/notes/${encodeURIComponent(ch.key)}">📘 读总结</a>` : ""}
              ${nextProb ? `<a class="btn primary sm" href="#/p/${encodeURIComponent(nextProb.slug)}">${chDone > 0 && chDone < ch.count ? "继续做题" : "开始做题"}</a>` : ""}
            </div>
          </article>
        `;
      }).join("")}
    </section>
  `;
  renderDrawer();
}

/* ------------------------------------------------------------------ */
/* 视图 2：章节知识点总结                                               */
/* ------------------------------------------------------------------ */

async function renderNotes(chapterKey) {
  state.view = "notes";
  state.chapterKey = chapterKey;
  state.slug = null;
  const main = $("#main");
  main.classList.remove("wide-problem");
  main.innerHTML = '<div class="loading-box">正在加载知识点总结…</div>';
  renderDrawer();

  let data;
  try {
    data = await api(`/api/notes/${encodeURIComponent(chapterKey)}`);
  } catch (err) {
    main.innerHTML = `<div class="card"><p>${escapeHtml(err.message)}</p><a class="btn sm" href="#/">返回学习路线</a></div>`;
    return;
  }

  const toc = [];
  const bodyHtml = md(data.markdown, toc);
  const chIdx = state.chapters.findIndex((c) => c.key === chapterKey);
  const ch = state.chapters[chIdx];
  const prevCh = chIdx > 0 ? state.chapters[chIdx - 1] : null;
  const nextCh = chIdx >= 0 && chIdx + 1 < state.chapters.length ? state.chapters[chIdx + 1] : null;

  main.innerHTML = `
    <div class="view-head">
      <h2>📘 ${escapeHtml(data.name)} · 知识点总结</h2>
      <a class="btn sm" href="#/">← 学习路线</a>
    </div>
    ${toc.length ? `
      <nav class="toc-bar" id="notesToc">
        ${toc.map((t) => `<button class="toc-pill" data-scroll="${escapeHtml(t.id)}">${escapeHtml(t.title)}</button>`).join("")}
      </nav>` : ""}
    <article class="card md-body">${bodyHtml}</article>
    ${ch && ch.problems.length ? `
      <section class="card">
        <div class="card-title">
          <span>本章题目（${doneInChapter(ch)} / ${ch.count}）</span>
        </div>
        <div class="notes-prob-list">
          ${ch.problems.map((p) => {
            const st = statusOf(p.slug);
            return `
              <a class="notes-prob-item" href="#/p/${encodeURIComponent(p.slug)}">
                <span class="status-dot ${st === "done" ? "done" : st === "tried" ? "tried" : ""}"></span>
                <span class="prob-code">${escapeHtml(shortCode(p.slug))}</span>
                <span style="flex:1;font-weight:600">${escapeHtml(p.title)}</span>
                ${p.mode === "function" ? '<span class="fn-mini">函数题</span>' : ""}
                <span class="prob-stars">${difficultyStars(p.difficulty)}</span>
              </a>`;
          }).join("")}
        </div>
      </section>` : ""}
    <div class="pager">
      <div>${prevCh && prevCh.has_notes ? `<a class="btn sm" href="#/notes/${encodeURIComponent(prevCh.key)}">← 上一章：${escapeHtml(prevCh.name)}</a>` : ""}</div>
      <div>${nextCh && nextCh.has_notes ? `<a class="btn sm" href="#/notes/${encodeURIComponent(nextCh.key)}">下一章：${escapeHtml(nextCh.name)} →</a>` : ""}</div>
    </div>
  `;

  $$("[data-scroll]", main).forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = document.getElementById(btn.dataset.scroll);
      if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });
}

/* ------------------------------------------------------------------ */
/* 视图 3：题目页                                                       */
/* ------------------------------------------------------------------ */

async function renderProblemView(slug) {
  state.view = "problem";
  state.slug = slug;
  state.lastResult = null;
  state.lastRun = null;
  state.tab = isWideSplit() ? "code" : "statement";

  const main = $("#main");
  main.classList.add("wide-problem");
  main.innerHTML = '<div class="loading-box">正在加载题目…</div>';

  try {
    const [probRes, subRes] = await Promise.all([
      api(`/api/problem/${encodeURIComponent(slug)}`),
      api(`/api/submissions/${encodeURIComponent(slug)}`),
    ]);
    state.problem = probRes.problem;
    state.submissions = subRes.submissions || [];
    state.chapterKey = state.problem.chapter;
    state.collapsed[state.problem.chapter] = false;
  } catch (err) {
    main.innerHTML = `<div class="card"><p>${escapeHtml(err.message)}</p><a class="btn sm" href="#/">返回学习路线</a></div>`;
    return;
  }

  renderDrawer();
  paintProblem();
}

function paintProblem() {
  const p = state.problem;
  const main = $("#main");
  const all = allProblemsFlat();
  const idx = all.findIndex((item) => item.slug === p.slug);
  const prevP = idx > 0 ? all[idx - 1] : null;
  const nextP = idx >= 0 && idx + 1 < all.length ? all[idx + 1] : null;
  const isDone = statusOf(p.slug) === "done";
  const initialCode = loadDraft(p.slug) ?? p.starter_code ?? "";
  const defaultStdin = (p.samples && p.samples[0] && p.samples[0].input) || "";
  const rules = [...(p.forbid || []), ...(p.require || [])];

  const statementHtml = `
    <div class="card md-body">
      ${md(p.statement)}
    </div>

    ${p.mode === "function" && p.interface ? `
      <div class="card">
        <div class="card-title">判题机提供 / 你需要实现</div>
        <pre class="log-pre" style="margin:0">${escapeHtml(p.interface)}</pre>
      </div>` : ""}

    ${p.samples && p.samples.length ? `
      <div class="card">
        <div class="card-title">样例</div>
        ${p.samples.map((s, i) => `
          <div class="sample-box">
            <div class="sample-grid">
              <div class="sample-col">
                <div class="sample-head">
                  <span>样例输入 ${i + 1}</span>
                  <button class="btn sm" data-copy-sample="in-${i}">复制</button>
                </div>
                <pre class="sample-pre" id="sample-in-${i}">${escapeHtml(s.input)}</pre>
              </div>
              <div class="sample-col">
                <div class="sample-head">
                  <span>样例输出 ${i + 1}</span>
                  <button class="btn sm" data-copy-sample="out-${i}">复制</button>
                </div>
                <pre class="sample-pre" id="sample-out-${i}">${escapeHtml(s.output)}</pre>
              </div>
            </div>
          </div>`).join("")}
      </div>` : ""}

    ${(p.knowledge && p.knowledge.length) ? `
      <div class="card">
        <div class="card-title">
          <span>本题知识点</span>
          <a class="btn accent sm" href="#/notes/${encodeURIComponent(p.chapter)}">📘 查看本章总结 →</a>
        </div>
        <div class="knowledge-pills">
          ${p.knowledge.map((k) => `<span class="knowledge-pill">${escapeHtml(k)}</span>`).join("")}
        </div>
      </div>` : ""}

    ${rules.length ? `
      <div class="card">
        <div class="card-title">代码规范要求（违反将判 RULE）</div>
        <div class="rule-banner">
          <ul>${rules.map((r) => `<li>${escapeHtml(r)}</li>`).join("")}</ul>
        </div>
      </div>` : ""}

    <div class="card">
      <div class="card-title">数据范围与评测说明</div>
      ${p.constraints && p.constraints.length ? `
        <p style="margin:0 0 6px;font-weight:600;font-size:13.5px;">数据范围</p>
        <ul style="margin:0 0 10px;padding-left:20px;font-size:13.5px;">
          ${p.constraints.map((c) => `<li>${inlineMd(c)}</li>`).join("")}
        </ul>` : ""}
      ${p.out_of_scope && p.out_of_scope.length ? `
        <p style="margin:0 0 6px;font-weight:600;font-size:13.5px;">本题不考察</p>
        <ul style="margin:0 0 10px;padding-left:20px;font-size:13.5px;color:var(--text-2);">
          ${p.out_of_scope.map((c) => `<li>${inlineMd(c)}</li>`).join("")}
        </ul>` : ""}
      ${p.test_plan && p.test_plan.length ? `
        <table class="plan-table">
          <thead><tr><th>测试点</th><th>规模与特点</th><th>单点分值</th></tr></thead>
          <tbody>
            ${p.test_plan.map((g) => `
              <tr>
                <td>#${escapeHtml(g.range)}</td>
                <td>${inlineMd(g.scale)}</td>
                <td>${g.score} 分</td>
              </tr>`).join("")}
          </tbody>
        </table>` : ""}
    </div>

    ${p.hints && p.hints.length ? `
      <div class="card">
        <div class="card-title">提示（按需展开）</div>
        ${p.hints.map((h, i) => `
          <details class="hint-item">
            <summary>提示 ${i + 1}</summary>
            <p>${inlineMd(h)}</p>
          </details>`).join("")}
      </div>` : ""}
  `;

  const codeHtml = `
    <div class="card">
      ${p.mode === "function" ? `
        <div class="info-banner">
          <strong>函数补全题：</strong>编辑器已给出包含 <code>main</code> 的完整代码（可直接复制到 VS Code 本地编译调试）。请只在 <code>// &gt;&gt;&gt; BEGIN USER CODE</code> 与 <code>// &lt;&lt;&lt; END USER CODE</code> 之间补全函数或类，不要修改 <code>main</code>；提交时判题机会自动提取该区域，并配合官方 <code>main</code> 与内存检查编译评测（编译报错中的 <code>user.hpp</code> 即为你补全的区域）。
        </div>` : ""}
      <div class="editor-shell">
        <div class="editor-gutter" id="editorGutter">1</div>
        <textarea id="codeEditor" class="editor-textarea" spellcheck="false" autocomplete="off" autocorrect="off" autocapitalize="off">${escapeHtml(initialCode)}</textarea>
      </div>
      <div class="editor-actions">
        <div class="editor-actions-left">
          <button id="btnRun" class="btn">▶ 自测运行</button>
          <button id="btnSubmit" class="btn primary">🚀 提交判题 (Ctrl+Enter)</button>
        </div>
        <button id="btnResetCode" class="btn sm">↺ 重置为模板</button>
      </div>
      <details class="custom-run-box" open>
        <summary>自定义自测输入（默认已填入样例 1）</summary>
        <textarea id="customStdin" class="custom-stdin" spellcheck="false">${escapeHtml(defaultStdin)}</textarea>
        <div id="customRunOut"></div>
      </details>
    </div>
  `;

  main.innerHTML = `
    <section class="prob-header">
      <div class="prob-title-row">
        <h2>${escapeHtml(shortCode(p.slug))} · ${escapeHtml(p.title)}</h2>
        <span class="badge ${p.mode === "function" ? "mode-fn" : "mode-full"}">${p.mode === "function" ? "函数题" : "完整程序"}</span>
        ${isDone ? '<span class="badge ac">✓ 已通过</span>' : ""}
        <span style="color:#d97706;font-size:13px;">${difficultyStars(p.difficulty)}</span>
      </div>
      <div class="prob-meta-row">
        <span>时间限制：${p.time_limit_ms} ms</span>
        <span>内存限制：${p.memory_limit_mb} MiB</span>
        <span>比对：${escapeHtml(p.checker_text)}</span>
        ${(p.tags || []).map((t) => `<span class="badge tag">${escapeHtml(t)}</span>`).join("")}
      </div>
    </section>

    <div class="prob-split">
      <div class="split-left tab-panel ${state.tab === "statement" ? "active" : ""}" data-panel="statement">
        ${statementHtml}
      </div>

      <div class="split-right">
        <div class="tab-bar" id="probTabs">
          <button class="tab-btn ${state.tab === "statement" ? "active" : ""}" data-tab="statement">题面</button>
          <button class="tab-btn ${state.tab === "code" ? "active" : ""}" data-tab="code">代码</button>
          <button class="tab-btn ${state.tab === "result" ? "active" : ""}" data-tab="result">结果</button>
          <button class="tab-btn ${state.tab === "history" ? "active" : ""}" data-tab="history">记录 (${state.submissions.length})</button>
        </div>

        <div class="tab-panel ${state.tab === "code" ? "active" : ""}" data-panel="code">
          ${codeHtml}
        </div>
        <div class="tab-panel ${state.tab === "result" ? "active" : ""}" data-panel="result" id="resultPanel">
          <div class="card"><p style="color:var(--text-3);margin:0;">尚未提交。在「代码」标签页编写代码后点击「提交判题」。</p></div>
        </div>
        <div class="tab-panel ${state.tab === "history" ? "active" : ""}" data-panel="history" id="historyPanel"></div>
      </div>
    </div>

    <div class="pager">
      <div>${prevP ? `<a class="btn sm" href="#/p/${encodeURIComponent(prevP.slug)}">← 上一题：${escapeHtml(shortCode(prevP.slug))} ${escapeHtml(prevP.title)}</a>` : ""}</div>
      <div>${nextP ? `<a class="btn sm" href="#/p/${encodeURIComponent(nextP.slug)}">下一题：${escapeHtml(shortCode(nextP.slug))} ${escapeHtml(nextP.title)} →</a>` : ""}</div>
    </div>
  `;

  // Tab switching
  $$("[data-tab]", main).forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });

  // Copy buttons
  $$("[data-copy-sample]", main).forEach((btn) => {
    btn.addEventListener("click", async () => {
      const el = document.getElementById("sample-" + btn.dataset.copySample);
      if (!el) return;
      try {
        await navigator.clipboard.writeText(el.textContent);
        toast("已复制到剪贴板");
      } catch (_) {
        toast("复制失败，请手动选中复制", true);
      }
    });
  });

  bindEditor();
  renderHistoryPanel();
}

function switchTab(tab) {
  if (isWideSplit() && tab === "statement") tab = "code";
  state.tab = tab;
  $$("#probTabs .tab-btn").forEach((b) => b.classList.toggle("active", b.dataset.tab === tab));
  $$("[data-panel]").forEach((p) => p.classList.toggle("active", p.dataset.panel === tab));
}

function bindEditor() {
  const editor = $("#codeEditor");
  const gutter = $("#editorGutter");
  if (!editor) return;

  const updateGutter = () => {
    const lines = editor.value.split("\n").length;
    const nums = [];
    for (let i = 1; i <= lines; i++) nums.push(i);
    gutter.textContent = nums.join("\n");
  };

  editor.addEventListener("input", () => {
    updateGutter();
    clearTimeout(state.draftTimer);
    state.draftTimer = setTimeout(() => saveDraft(state.slug, editor.value), 250);
  });

  editor.addEventListener("scroll", () => {
    gutter.scrollTop = editor.scrollTop;
  });

  editor.addEventListener("keydown", (e) => {
    if (e.key === "Tab") {
      e.preventDefault();
      const s = editor.selectionStart;
      const end = editor.selectionEnd;
      editor.value = editor.value.slice(0, s) + "    " + editor.value.slice(end);
      editor.selectionStart = editor.selectionEnd = s + 4;
      updateGutter();
      saveDraft(state.slug, editor.value);
    } else if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      submitCode();
    }
  });

  $("#btnSubmit").addEventListener("click", submitCode);
  $("#btnRun").addEventListener("click", runCustomCode);
  $("#btnResetCode").addEventListener("click", () => {
    if (!confirm("确定把编辑器内容重置为题目模板吗？")) return;
    editor.value = state.problem.starter_code || "";
    updateGutter();
    saveDraft(state.slug, editor.value);
    toast("已重置为模板代码");
  });

  updateGutter();
}

/* ------------------------------------------------------------------ */
/* 提交、自测、结果与记录                                               */
/* ------------------------------------------------------------------ */

async function submitCode() {
  if (state.busy || !state.problem) return;
  const code = $("#codeEditor").value;
  saveDraft(state.slug, code);
  state.busy = true;
  $("#btnSubmit").disabled = true;
  $("#btnRun").disabled = true;
  switchTab("result");
  $("#resultPanel").innerHTML = '<div class="card"><div class="loading-box">正在编译并逐测试点判题…</div></div>';

  try {
    const res = await api("/api/submit", {
      method: "POST",
      body: JSON.stringify({ slug: state.slug, code }),
    });
    state.progress = res.progress || state.progress;
    state.lastResult = res.submission;
    renderResultPanel(res.submission);
    renderTopProgress();
    renderDrawer();
    await refreshSubmissions();
    if (res.submission.verdict === "AC") {
      toast("恭喜通过全部测试点！");
    }
  } catch (err) {
    $("#resultPanel").innerHTML = `<div class="card"><div class="verdict-banner verdict-RE">提交失败：${escapeHtml(err.message)}</div></div>`;
  } finally {
    state.busy = false;
    if ($("#btnSubmit")) $("#btnSubmit").disabled = false;
    if ($("#btnRun")) $("#btnRun").disabled = false;
  }
}

async function runCustomCode() {
  if (state.busy || !state.problem) return;
  const code = $("#codeEditor").value;
  const stdin = $("#customStdin").value;
  saveDraft(state.slug, code);
  state.busy = true;
  $("#btnSubmit").disabled = true;
  $("#btnRun").disabled = true;
  const out = $("#customRunOut");
  out.innerHTML = '<div class="loading-box" style="padding:16px">正在编译运行…</div>';

  try {
    const res = await api("/api/run", {
      method: "POST",
      body: JSON.stringify({ slug: state.slug, code, stdin }),
    });
    const r = res.result;
    const vText = VERDICT_TEXT[r.verdict] || r.verdict;
    out.innerHTML = `
      <div style="margin-top:10px">
        <div class="verdict-banner verdict-${escapeHtml(r.verdict)}" style="padding:9px 12px;margin-bottom:8px;">
          <span>${escapeHtml(r.verdict)} · ${escapeHtml(vText)}</span>
          <span style="font-weight:500;font-size:12.5px;">${r.time_ms || 0} ms ${r.message ? "· " + escapeHtml(r.message) : ""}</span>
        </div>
        ${r.compile_log ? `<p style="margin:6px 0 2px;font-size:12px;color:var(--text-2)">编译 / 规范日志</p><pre class="log-pre">${escapeHtml(r.compile_log)}</pre>` : ""}
        ${r.verdict !== "CE" && r.verdict !== "RULE" ? `
          <p style="margin:6px 0 2px;font-size:12px;color:var(--text-2)">标准输出 (stdout)</p>
          <pre class="log-pre">${escapeHtml(r.stdout || "(空)")}</pre>
          ${r.stderr ? `<p style="margin:6px 0 2px;font-size:12px;color:var(--wa)">标准错误 (stderr)</p><pre class="log-pre">${escapeHtml(r.stderr)}</pre>` : ""}
        ` : ""}
      </div>
    `;
  } catch (err) {
    out.innerHTML = `<div class="verdict-banner verdict-RE" style="margin-top:10px">${escapeHtml(err.message)}</div>`;
  } finally {
    state.busy = false;
    if ($("#btnSubmit")) $("#btnSubmit").disabled = false;
    if ($("#btnRun")) $("#btnRun").disabled = false;
  }
}

function renderResultPanel(sub) {
  const panel = $("#resultPanel");
  if (!panel) return;
  const v = sub.verdict;
  const vText = VERDICT_TEXT[v] || v;
  const tests = sub.tests || [];
  const failed = tests.find((t) => t.verdict !== "AC" && t.verdict !== "SKIP");

  panel.innerHTML = `
    <div class="card">
      <div class="verdict-banner verdict-${escapeHtml(v)}">
        <span>${escapeHtml(v)} · ${escapeHtml(vText)}</span>
        <span style="font-size:13.5px;">得分 ${sub.score ?? 0} / 100 · 通过 ${sub.passed ?? 0}/${sub.total ?? tests.length} · 最慢 ${sub.max_time_ms ?? 0} ms</span>
      </div>

      ${sub.compile_log ? `
        <div class="diff-block">
          <h4>${v === "RULE" ? "代码规范检查未通过" : v === "CE" ? "编译错误日志" : "编译器警告"}</h4>
          <pre class="log-pre">${escapeHtml(sub.compile_log)}</pre>
        </div>` : ""}

      ${tests.length ? `
        <div class="test-grid">
          ${tests.map((t) => `
            <div class="test-cell verdict-${escapeHtml(t.verdict)}">
              <div class="t-idx">#${t.index} <span class="t-v">${escapeHtml(t.verdict)}</span></div>
              <div class="t-ms">${t.verdict === "SKIP" ? "跳过" : `${t.time_ms} ms · ${t.score}分`}</div>
            </div>`).join("")}
        </div>` : ""}

      ${failed ? `
        <div class="diff-block">
          <h4>测试点 #${failed.index} 未通过：${escapeHtml(failed.message || VERDICT_TEXT[failed.verdict] || failed.verdict)}</h4>
          <p style="margin:6px 0 2px;font-size:12px;color:var(--text-2)">输入</p>
          <pre class="log-pre">${escapeHtml(failed.input)}</pre>
          <p style="margin:8px 0 2px;font-size:12px;color:var(--text-2)">期望输出</p>
          <pre class="log-pre">${escapeHtml(failed.expected)}</pre>
          <p style="margin:8px 0 2px;font-size:12px;color:var(--text-2)">实际输出</p>
          <pre class="log-pre">${escapeHtml(failed.actual || "(空)")}</pre>
          ${failed.stderr ? `<p style="margin:8px 0 2px;font-size:12px;color:var(--wa)">标准错误 (stderr)</p><pre class="log-pre">${escapeHtml(failed.stderr)}</pre>` : ""}
        </div>` : ""}
    </div>
  `;
}

async function refreshSubmissions() {
  if (!state.slug) return;
  try {
    const res = await api(`/api/submissions/${encodeURIComponent(state.slug)}`);
    state.submissions = res.submissions || [];
    const tabBtn = $('#probTabs [data-tab="history"]');
    if (tabBtn) tabBtn.textContent = `记录 (${state.submissions.length})`;
    renderHistoryPanel();
  } catch (_) { /* ignore */ }
}

function renderHistoryPanel() {
  const panel = $("#historyPanel");
  if (!panel) return;
  if (!state.submissions.length) {
    panel.innerHTML = '<div class="card"><p style="color:var(--text-3);margin:0;">本题暂无提交记录。</p></div>';
    return;
  }
  panel.innerHTML = `
    <div class="card">
      ${state.submissions.map((s) => `
        <div class="hist-row">
          <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
            <span class="v-pill verdict-${escapeHtml(s.verdict)}">${escapeHtml(s.verdict)}</span>
            <strong>${s.score ?? 0} 分</strong>
            <span style="font-size:12px;color:var(--text-3)">${escapeHtml((s.created_at || "").replace("T", " ").slice(0, 19))}</span>
          </div>
          <div style="display:flex;gap:6px;">
            <button class="btn sm" data-view-sub="${escapeHtml(s.id)}">查看结果</button>
            <button class="btn sm" data-load-sub="${escapeHtml(s.id)}">载入代码</button>
          </div>
        </div>`).join("")}
    </div>
  `;

  $$("[data-view-sub]", panel).forEach((btn) => {
    btn.addEventListener("click", async () => {
      try {
        const res = await api(`/api/submission/${encodeURIComponent(state.slug)}/${encodeURIComponent(btn.dataset.viewSub)}`);
        renderResultPanel(res.submission);
        switchTab("result");
      } catch (err) { toast(err.message, true); }
    });
  });

  $$("[data-load-sub]", panel).forEach((btn) => {
    btn.addEventListener("click", async () => {
      try {
        const res = await api(`/api/submission/${encodeURIComponent(state.slug)}/${encodeURIComponent(btn.dataset.loadSub)}`);
        const editor = $("#codeEditor");
        if (editor) {
          editor.value = res.submission.source || "";
          editor.dispatchEvent(new Event("input"));
          switchTab("code");
          toast("已载入该次提交代码");
        }
      } catch (err) { toast(err.message, true); }
    });
  });
}

/* ------------------------------------------------------------------ */
/* 路由与全局事件                                                       */
/* ------------------------------------------------------------------ */

function handleRoute() {
  const hash = location.hash || "#/";
  const notesMatch = /^#\/notes\/([^/]+)$/.exec(hash);
  if (notesMatch) {
    renderNotes(decodeURIComponent(notesMatch[1]));
    return;
  }
  const probMatch = /^#\/p\/([^/]+)$/.exec(hash);
  if (probMatch) {
    renderProblemView(decodeURIComponent(probMatch[1]));
    return;
  }
  renderHome();
}

function applyTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  try { localStorage.setItem("cppoj:theme", theme); } catch (_) { /* ignore */ }
}

function bindGlobal() {
  $("#drawerToggle").addEventListener("click", () => {
    $("#drawer").classList.contains("open") ? closeDrawer() : openDrawer();
  });
  $("#drawerClose").addEventListener("click", closeDrawer);
  $("#drawerBackdrop").addEventListener("click", closeDrawer);

  $("#themeToggle").addEventListener("click", () => {
    const cur = document.documentElement.getAttribute("data-theme") || "light";
    applyTheme(cur === "dark" ? "light" : "dark");
  });

  $("#searchInput").addEventListener("input", (e) => {
    state.search = e.target.value;
    renderDrawer();
    if (window.innerWidth < 1200 && state.search.trim()) openDrawer();
  });

  $$("#filterBar .chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      state.filter = chip.dataset.filter;
      $$("#filterBar .chip").forEach((c) => c.classList.toggle("active", c === chip));
      renderDrawer();
    });
  });

  $("#resetProgress").addEventListener("click", async () => {
    if (!confirm("确定清空本机所有做题进度吗？此操作不可撤销。")) return;
    try {
      await api("/api/reset", { method: "POST", body: JSON.stringify({ confirm: true }) });
      const res = await api("/api/progress");
      state.progress = res.progress;
      renderTopProgress();
      renderDrawer();
      handleRoute();
      toast("进度已清空");
    } catch (err) {
      toast(err.message, true);
    }
  });

  window.addEventListener("hashchange", handleRoute);
  window.addEventListener("resize", () => {
    if (state.view === "problem" && isWideSplit() && state.tab === "statement") {
      switchTab("code");
    }
  });
}

async function init() {
  let savedTheme = "light";
  try { savedTheme = localStorage.getItem("cppoj:theme") || "light"; } catch (_) { /* ignore */ }
  applyTheme(savedTheme);
  bindGlobal();

  try {
    const meta = await api("/api/meta");
    state.chapters = meta.chapters || [];
    state.progress = meta.progress || state.progress;
    state.compiler = meta.compiler || "";
    renderTopProgress();
    renderDrawer();
    handleRoute();
  } catch (err) {
    $("#main").innerHTML = `<div class="card"><p>${escapeHtml(err.message)}</p></div>`;
  }
}

init();

/* C-OJ 前端：原生 JS，无构建步骤。 */

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

const VERDICT_TEXT = {
  AC: "通过",
  WA: "答案错误",
  TLE: "超出时间限制",
  RE: "运行错误",
  CE: "编译错误",
  OLE: "输出超限",
  OK: "运行成功",
  SKIP: "未运行",
};

const VERDICT_ICON = {
  AC: "✓",
  WA: "×",
  TLE: "⏱",
  RE: "!",
  CE: "C",
  OLE: "≫",
  OK: "✓",
  SKIP: "·",
};

const state = {
  chapters: [],
  progress: { accepted: {}, attempts: {}, history: [] },
  gcc: "",
  slug: null,
  problem: null,
  submissions: [],
  filter: "all",
  search: "",
  tab: "problem",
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
  } catch (err) {
    throw new Error("无法连接判题服务器，请确认 python oj.py 仍在运行");
  }
  const data = await res.json().catch(() => ({ ok: false, error: "服务器返回了非 JSON 内容" }));
  if (!res.ok || data.ok === false) throw new Error(data.error || `请求失败（HTTP ${res.status}）`);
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
  try { localStorage.setItem(`coj:code:${slug}`, code); } catch (_) { /* 隐私模式 */ }
}

function loadDraft(slug) {
  try { return localStorage.getItem(`coj:code:${slug}`); } catch (_) { return null; }
}

function difficultyStars(n) {
  return "★".repeat(n) + "☆".repeat(Math.max(0, 5 - n));
}

/* ------------------------------------------------------------------ */
/* Markdown 渲染（含简单 LaTeX）                                        */
/* ------------------------------------------------------------------ */

const MATH_MAP = {
  le: "≤", leq: "≤", ge: "≥", geq: "≥", ne: "≠", neq: "≠",
  times: "×", cdot: "·", pm: "±", mp: "∓", infty: "∞",
  to: "→", rightarrow: "→", Rightarrow: "⇒", leftarrow: "←",
  approx: "≈", equiv: "≡", ldots: "…", cdots: "…", dots: "…",
  bmod: "mod", mod: "mod", quad: " ", qquad: "  ",
  log: "log", ln: "ln", sin: "sin", cos: "cos", tan: "tan", sqrt: "√",
  max: "max", min: "min", sum: "∑", prod: "∏", pi: "π", alpha: "α", beta: "β", theta: "θ",
  lfloor: "⌊", rfloor: "⌋", lceil: "⌈", rceil: "⌉", angle: "∠", perp: "⊥", parallel: "∥",
  because: "∵", therefore: "∴", mid: "|", ast: "∗", star: "⋆", circ: "∘",
};

function mathHtml(expr) {
  let s = escapeHtml(expr);
  s = s.replace(/\\([a-zA-Z]+)/g, (m, name) => (name in MATH_MAP ? MATH_MAP[name] : m));
  s = s.replace(/\\[,;: ]/g, " ");
  s = s.replace(/\^\{([^{}]*)\}/g, "<sup>$1</sup>").replace(/\^(\w)/g, "<sup>$1</sup>");
  s = s.replace(/_\{([^{}]*)\}/g, "<sub>$1</sub>").replace(/_(\w)/g, "<sub>$1</sub>");
  return `<span class="math">${s}</span>`;
}

function inlineMd(text) {
  const tokens = [];
  let html = String(text ?? "");
  // 行内代码
  html = html.replace(/`([^`]+)`/g, (m, code) => {
    tokens.push(`<code>${escapeHtml(code)}</code>`);
    return `\u0001${tokens.length - 1}\u0002`;
  });
  // 行内公式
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

function md(src) {
  const lines = String(src ?? "").replace(/\r\n/g, "\n").split("\n");
  const out = [];
  let i = 0;
  const isTableSep = (line) => /^\s*\|?[\s:|-]+\|[\s:|-]*\|?\s*$/.test(line) && line.includes("-");

  while (i < lines.length) {
    const line = lines[i];

    // 代码块
    if (/^\s*```/.test(line)) {
      const lang = line.replace(/^\s*```/, "").trim();
      const buf = [];
      i++;
      while (i < lines.length && !/^\s*```/.test(lines[i])) { buf.push(lines[i]); i++; }
      i++;
      out.push(`<pre><code class="lang-${escapeHtml(lang)}">${escapeHtml(buf.join("\n"))}</code></pre>`);
      continue;
    }

    // 标题
    const heading = /^(#{1,6})\s+(.*)$/.exec(line);
    if (heading) {
      const level = Math.min(6, heading[1].length);
      out.push(`<h${level}>${inlineMd(heading[2])}</h${level}>`);
      i++;
      continue;
    }

    // 行间公式
    const displayMath = /^\s*\$\$(.+?)\$\$\s*$/.exec(line);
    if (displayMath) {
      out.push(`<div class="math-block">${mathHtml(displayMath[1])}</div>`);
      i++;
      continue;
    }

    // 分隔线
    if (/^\s*(-{3,}|\*{3,})\s*$/.test(line)) { out.push("<hr>"); i++; continue; }

    // 表格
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

    // 引用
    if (/^\s*>\s?/.test(line)) {
      const buf = [];
      while (i < lines.length && /^\s*>\s?/.test(lines[i])) {
        buf.push(lines[i].replace(/^\s*>\s?/, ""));
        i++;
      }
      out.push(`<blockquote>${md(buf.join("\n"))}</blockquote>`);
      continue;
    }

    // 列表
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

    // 空行
    if (line.trim() === "") { i++; continue; }

    // 段落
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

function splitRow(line) {
  let s = line.trim();
  if (s.startsWith("|")) s = s.slice(1);
  if (s.endsWith("|")) s = s.slice(0, -1);
  return s.split("|").map((c) => c.trim());
}

/* ------------------------------------------------------------------ */
/* 渲染：顶栏 / 侧栏                                                    */
/* ------------------------------------------------------------------ */

function totalProblems() {
  return state.chapters.reduce((sum, ch) => sum + ch.count, 0);
}

function acceptedCount() {
  return Object.keys(state.progress.accepted || {}).filter((slug) => {
    return state.chapters.some((ch) => ch.problems.some((p) => p.slug === slug));
  }).length;
}

function renderTop() {
  const total = totalProblems();
  const done = acceptedCount();
  const rate = total ? Math.round((done / total) * 100) : 0;
  const attempts = Object.keys(state.progress.attempts || {}).length;
  $("#topstats").innerHTML = `
    <span class="stat-pill accent">已通过 <b>${done}</b> / ${total}</span>
    <span class="stat-pill">通过率 <b>${rate}%</b></span>
    <span class="stat-pill">练过 <b>${attempts}</b> 题</span>
  `;
  const version = /(\d+\.\d+\.\d+)/.exec(state.gcc || "");
  $("#gccInfo").textContent = version ? `判题机：gcc ${version[1]}` : "判题机：gcc";
}

function renderWelcomeStats() {
  const box = $("#welcomeStats");
  if (!box) return;
  const countEl = $("#totalProblemCount");
  if (countEl) countEl.textContent = totalProblems();
  box.innerHTML = state.chapters.map((ch) => `
    <div class="welcome-stat">
      <b>${ch.count}</b>
      <span>${escapeHtml(ch.name)} · 已完成 ${doneInChapter(ch)} / ${ch.count}</span>
    </div>
  `).join("");
}

function doneInChapter(chapter) {
  return chapter.problems.filter((p) => state.progress.accepted[p.slug]).length;
}

function statusOf(slug) {
  if (state.progress.accepted[slug]) return "done";
  if (state.progress.attempts[slug]) return "tried";
  return "";
}

function renderSidebar() {
  const q = state.search.trim().toLowerCase();
  const progressBox = $("#chapterProgress");
  if (progressBox) {
    progressBox.innerHTML = state.chapters.map((ch) => {
      const done = doneInChapter(ch);
      const pct = ch.count ? (done / ch.count) * 100 : 0;
      return `
        <div class="chapter-progress">
          <div class="cp-row"><span>${escapeHtml(ch.name)}</span><b>${done}/${ch.count}</b></div>
          <div class="cp-bar"><span style="width:${pct}%"></span></div>
        </div>`;
    }).join("");
  }

  const groups = state.chapters.map((ch) => {
    let items = ch.problems;
    if (state.filter === "todo") items = items.filter((p) => !state.progress.accepted[p.slug]);
    if (state.filter === "done") items = items.filter((p) => !!state.progress.accepted[p.slug]);
    if (q) {
      items = items.filter((p) =>
        (p.title + " " + p.slug + " " + (p.tags || []).join(" ") + " " + ch.name).toLowerCase().includes(q));
    }
    if (!items.length) return "";
    return `
      <div class="chapter-group">
        <div class="chapter-head">
          <span class="dot"></span>${escapeHtml(ch.name)}
          <span class="count">${doneInChapter(ch)}/${ch.count}</span>
        </div>
        ${items.map((p) => {
          const st = statusOf(p.slug);
          return `
            <button class="problem-item ${p.slug === state.slug ? "active" : ""}" data-slug="${p.slug}">
              <span class="pidx">${String(p.order).padStart(2, "0")}</span>
              <span class="ptitle" title="${escapeHtml(p.title)}">${escapeHtml(p.title)}</span>
              <span class="pdiff">${difficultyStars(p.difficulty)}</span>
              <span class="pstatus ${st}">${st === "done" ? "✓" : st === "tried" ? "•" : ""}</span>
            </button>`;
        }).join("")}
      </div>`;
  }).join("");

  $("#chapterList").innerHTML = groups || `<div class="empty-hint">没有匹配的题目</div>`;
  $$("#chapterList .problem-item").forEach((btn) => {
    btn.addEventListener("click", () => openProblem(btn.dataset.slug));
  });
}

/* ------------------------------------------------------------------ */
/* 打开题目                                                            */
/* ------------------------------------------------------------------ */

async function openProblem(slug) {
  if (state.busy) return;
  if (state.slug && state.slug !== slug) {
    const editor = $("#code");
    if (editor) saveDraft(state.slug, editor.value);
  }
  state.slug = slug;
  state.tab = "problem";
  state.lastResult = null;
  state.lastRun = null;
  if (location.hash !== "#" + slug) history.replaceState(null, "", "#" + slug);
  $("#welcome")?.remove();
  $("#main").innerHTML = `<div class="scroll-area"><p style="color:var(--text-faint)">正在加载题目…</p></div>`;

  let problem, subs;
  try {
    [problem, subs] = await Promise.all([
      api(`/api/problem/${encodeURIComponent(slug)}`),
      api(`/api/submissions/${encodeURIComponent(slug)}`).catch(() => ({ submissions: [] })),
    ]);
  } catch (err) {
    $("#main").innerHTML = `<div class="scroll-area"><p style="color:var(--red)">${escapeHtml(err.message)}</p></div>`;
    toast(err.message, true);
    return;
  }
  state.problem = problem.problem;
  state.submissions = subs.submissions || [];

  const draft = loadDraft(slug);
  let source = draft;
  if (source === null && state.submissions.length) {
    try {
      const detail = await api(`/api/submission/${encodeURIComponent(slug)}/${state.submissions[0].id}`);
      source = detail.submission.source;
    } catch (_) { /* 忽略 */ }
  }
  state.code = source ?? state.problem.starter_code ?? "";
  renderProblem();
  renderSidebar();
}

function renderProblem() {
  const p = state.problem;
  if (!p) return;
  const scoreSum = p.total_score;

  $("#main").innerHTML = `
    <div class="problem-view">
      <section class="pane problem-pane">
        <div class="problem-head">
          <div class="breadcrumb">${escapeHtml(p.chapter_name)} / 第 ${p.order} 题 · 测试点 ${p.test_count} 个 · 满分 ${scoreSum}</div>
          <h2>${escapeHtml(p.title)}</h2>
          <div class="meta-chips">
            <span class="meta-chip diff" title="难度">${difficultyStars(p.difficulty)} ${p.difficulty_text}</span>
            <span class="meta-chip">时间 ${p.time_limit_ms} ms</span>
            <span class="meta-chip">内存 ${p.memory_limit_mb} MB</span>
            <span class="meta-chip">${escapeHtml(p.checker_text)}</span>
            ${(p.tags || []).map((t) => `<span class="meta-chip tag">${escapeHtml(t)}</span>`).join("")}
          </div>
        </div>
        <div class="tabs">
          <button class="tab ${state.tab === "problem" ? "active" : ""}" data-tab="problem">题目</button>
          <button class="tab ${state.tab === "history" ? "active" : ""}" data-tab="history">提交记录 ${state.submissions.length ? `(${state.submissions.length})` : ""}</button>
        </div>
        <div class="scroll-area" id="problemBody"></div>
      </section>

      <section class="pane editor-pane">
        <div class="editor-head">
          <span class="file-tab">main.c</span>
          <span class="spacer"></span>
          <button class="mini-btn" id="resetCode" title="恢复为题目初始模板">重置代码</button>
        </div>
        <div class="editor-wrap">
          <pre class="gutter" id="gutter" aria-hidden="true"></pre>
          <textarea id="code" spellcheck="false" autocapitalize="off" autocomplete="off"
            aria-label="代码编辑器"></textarea>
        </div>
        <div class="editor-bar">
          <button class="btn primary" id="submitBtn">提交评测 <span class="kbd">Ctrl+↵</span></button>
          <button class="btn" id="toggleCustom">自测输入</button>
          <span class="spacer"></span>
          <span class="check-label">逐测试点判题，失败即停</span>
        </div>
        <div class="custom-input" id="customPanel">
          <div class="ci-head">
            <span>自定义输入（只运行，不计分）</span>
            <span><button class="mini-btn" id="fillSample">填入样例 1</button></span>
          </div>
          <textarea id="customStdin" placeholder="在这里粘贴输入数据…"></textarea>
          <div style="margin-top:8px;display:flex;gap:8px;align-items:center">
            <button class="btn" id="runBtn">运行</button>
            <span style="font-size:11px;color:var(--text-faint)" id="runHint">仅执行一次，用来调试</span>
          </div>
        </div>
        <div class="result" id="result"></div>
      </section>
    </div>
  `;

  renderProblemBody();
  bindEditor();
  renderResult(state.lastResult ? { kind: "submit", result: state.lastResult } : null);
}

function renderProblemBody() {
  const p = state.problem;
  const body = $("#problemBody");
  if (!body) return;
  if (state.tab === "history") {
    body.innerHTML = renderHistory();
    $$("[data-load-submission]").forEach((btn) => {
      btn.addEventListener("click", () => loadSubmission(btn.dataset.loadSubmission));
    });
    $$("[data-view-submission]").forEach((btn) => {
      btn.addEventListener("click", () => viewSubmission(btn.dataset.viewSubmission));
    });
    return;
  }
  const constraints = (p.constraints || []).map((c) => `<li>${inlineMd(c)}</li>`).join("");
  const oos = (p.out_of_scope || []).map((c) => `<li>${inlineMd(c)}</li>`).join("");
  const planRows = (p.test_plan || []).map((row) => `
    <tr>
      <td>${escapeHtml(row.range)}</td>
      <td>${inlineMd(row.scale)}</td>
      <td class="score">${row.score} 分</td>
    </tr>`).join("");
  const hints = (p.hints || []).length
    ? `<details class="hints"><summary>卡住了？点开看提示（不直接给代码）</summary>
         <ol>${p.hints.map((h) => `<li>${inlineMd(h)}</li>`).join("")}</ol>
       </details>` : "";
  const samples = (p.samples || []).map((s, idx) => `
    <div class="sample-block">
      <div class="sample-grid">
        <div class="sample">
          <div class="sample-head"><span>输入 #${idx + 1}</span>
            <button class="copy-btn" data-copy="in${idx}">复制</button></div>
          <pre id="sample-in-${idx}">${escapeHtml(s.input)}</pre>
        </div>
        <div class="sample">
          <div class="sample-head"><span>输出 #${idx + 1}</span>
            <button class="copy-btn" data-copy="out${idx}">复制</button></div>
          <pre id="sample-out-${idx}">${escapeHtml(s.output)}</pre>
        </div>
      </div>
    </div>`).join("");

  body.innerHTML = `
    <article class="statement">${md(p.statement)}</article>
    <section class="spec-section">
      <h3 class="spec-title">样例</h3>
      ${samples}
    </section>
    <section class="spec-section">
      <h3 class="spec-title">数据范围与约定</h3>
      <ul class="constraint-list">${constraints || "<li>保证所有输入合法。</li>"}</ul>
    </section>
    <section class="spec-section">
      <h3 class="spec-title">测试点构成</h3>
      <table class="plan-table">
        <thead><tr><th style="width:96px">测试点</th><th>数据规模</th><th style="width:70px">分值</th></tr></thead>
        <tbody>${planRows}</tbody>
      </table>
      <div class="plan-note">按测试点给分；一旦某个测试点未通过，后面的测试点不再运行。${p.checker === "tokens" ? "输出比对忽略行末空格与多余空行。" : ""}</div>
    </section>
    ${oos ? `<section class="spec-section">
      <h3 class="spec-title">本题不考察的边界</h3>
      <ul class="oos-list">${oos}</ul>
    </section>` : ""}
    ${hints}
  `;
  bindCopyButtons();
}

function bindCopyButtons() {
  $$(".copy-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const key = btn.dataset.copy;
      const idx = key.replace(/\D/g, "");
      const isIn = key.startsWith("in");
      const text = isIn ? $("#sample-in-" + idx)?.textContent : $("#sample-out-" + idx)?.textContent;
      if (text == null) return;
      try {
        await navigator.clipboard.writeText(text);
        toast("已复制");
      } catch (_) {
        toast("复制失败，请手动选择", true);
      }
    });
  });
}

function renderHistory() {
  if (!state.submissions.length) {
    return `<div class="empty-hint">还没有提交记录。写好代码，点「提交评测」试试。</div>`;
  }
  return `<div class="history-list">${state.submissions.map((s) => `
    <div class="history-item">
      <span class="hv ${s.verdict}">${escapeHtml(s.verdict)}</span>
      <div class="hmeta">
        ${s.score} 分 · 通过 ${s.passed}/${s.total}
        <small>${escapeHtml((s.created_at || "").replace("T", " "))}</small>
      </div>
      <button class="mini-btn" data-view-submission="${s.id}">查看结果</button>
      <button class="mini-btn" data-load-submission="${s.id}">载入代码</button>
    </div>`).join("")}</div>`;
}

/* ------------------------------------------------------------------ */
/* 编辑器                                                              */
/* ------------------------------------------------------------------ */

function bindEditor() {
  const code = $("#code");
  const gutter = $("#gutter");
  code.value = state.code || "";
  updateGutter();

  code.addEventListener("input", () => {
    state.code = code.value;
    updateGutter();
    clearTimeout(state.draftTimer);
    state.draftTimer = setTimeout(() => saveDraft(state.slug, code.value), 350);
  });

  code.addEventListener("scroll", () => { gutter.scrollTop = code.scrollTop; });

  code.addEventListener("keydown", (e) => {
    if (e.key === "Tab") {
      e.preventDefault();
      const start = code.selectionStart, end = code.selectionEnd;
      code.setRangeText("    ", start, end, "end");
      state.code = code.value;
      updateGutter();
    }
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      submitCode();
    }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") {
      e.preventDefault();
      saveDraft(state.slug, code.value);
      toast("草稿已保存到本机");
    }
  });

  $("#submitBtn").addEventListener("click", submitCode);
  $("#toggleCustom").addEventListener("click", () => {
    $("#customPanel").classList.toggle("open");
  });
  $("#runBtn").addEventListener("click", runCustom);
  $("#fillSample").addEventListener("click", () => {
    const sample = (state.problem?.samples || [])[0];
    if (sample) $("#customStdin").value = sample.input;
  });
  $("#resetCode").addEventListener("click", () => {
    if (!confirm("恢复为题目初始模板？当前代码将被覆盖（草稿也会清除）。")) return;
    try { localStorage.removeItem(`coj:code:${state.slug}`); } catch (_) { /* ignore */ }
    state.code = state.problem.starter_code || "";
    code.value = state.code;
    updateGutter();
  });

  $$("[data-tab]").forEach((tab) => {
    tab.addEventListener("click", () => {
      state.tab = tab.dataset.tab;
      $$("[data-tab]").forEach((t) => t.classList.toggle("active", t === tab));
      renderProblemBody();
    });
  });
}

function updateGutter() {
  const code = $("#code");
  const gutter = $("#gutter");
  if (!code || !gutter) return;
  const count = Math.max(1, code.value.split("\n").length);
  let lines = "";
  for (let i = 1; i <= count; i++) lines += i + "\n";
  gutter.textContent = lines;
  gutter.scrollTop = code.scrollTop;
}

/* ------------------------------------------------------------------ */
/* 提交 / 自测                                                          */
/* ------------------------------------------------------------------ */

async function submitCode() {
  if (state.busy || !state.problem) return;
  const code = $("#code").value;
  if (!code.trim()) { toast("代码是空的", true); return; }
  state.busy = true;
  const btn = $("#submitBtn");
  btn.disabled = true;
  btn.textContent = "评测中…";
  saveDraft(state.slug, code);
  renderJudging();
  try {
    const data = await api("/api/submit", {
      method: "POST",
      body: JSON.stringify({ slug: state.slug, code }),
    });
    state.lastResult = data.submission;
    state.progress = data.progress;
    renderTop();
    renderSidebar();
    renderResult({ kind: "submit", result: data.submission });
    refreshSubmissions();
  } catch (err) {
    toast(err.message, true);
    renderResult(null);
  } finally {
    state.busy = false;
    btn.disabled = false;
    btn.innerHTML = '提交评测 <span class="kbd">Ctrl+↵</span>';
  }
}

function renderJudging() {
  const result = $("#result");
  if (!result) return;
  result.innerHTML = `
    <div class="verdict-banner">
      <div class="verdict-badge" style="background:var(--accent-soft);color:var(--accent)">…</div>
      <div class="verdict-main">
        <div class="verdict-title">正在编译并运行测试点</div>
        <div class="verdict-sub">每个测试点单独运行，通常 1–2 秒完成</div>
      </div>
    </div>
    <div class="test-grid">${Array.from({ length: state.problem?.test_count || 0 },
      (_, i) => `<span class="test-chip skip">${i + 1}</span>`).join("")}</div>`;
}

async function runCustom() {
  if (state.busy || !state.problem) return;
  const code = $("#code").value;
  const stdin = $("#customStdin").value;
  state.busy = true;
  const btn = $("#runBtn");
  btn.disabled = true;
  btn.textContent = "运行中…";
  try {
    const data = await api("/api/run", {
      method: "POST",
      body: JSON.stringify({ slug: state.slug, code, stdin }),
    });
    state.lastRun = data.result;
    renderRunResult(data.result);
  } catch (err) {
    toast(err.message, true);
  } finally {
    state.busy = false;
    btn.disabled = false;
    btn.textContent = "运行";
  }
}

function renderRunResult(run) {
  const result = $("#result");
  if (!result) return;
  const v = run.verdict;
  result.innerHTML = `
    <div class="verdict-banner">
      <div class="verdict-badge v-${v === "OK" ? "AC" : v}">${VERDICT_ICON[v] || "?"}</div>
      <div class="verdict-main">
        <div class="verdict-title">${v === "OK" ? "运行成功" : VERDICT_TEXT[v] || v}${v === "CE" ? "" : ` · ${run.time_ms} ms`}</div>
        <div class="verdict-sub">自测运行，不计分。输出需自己对照题目要求检查。</div>
      </div>
    </div>
    ${run.compile_log ? `<pre class="compile-log">${escapeHtml(run.compile_log)}</pre>` : ""}
    ${run.message ? `<div class="ce-tip">${escapeHtml(run.message)}</div>` : ""}
    <div class="detail-block">
      <div class="detail-title">程序输出（stdout）</div>
      <pre class="detail-pre">${escapeHtml(run.stdout || "（无输出）")}</pre>
      ${run.stderr ? `<div class="detail-title">错误输出（stderr）</div>
        <pre class="detail-pre">${escapeHtml(run.stderr)}</pre>` : ""}
    </div>`;
}

async function refreshSubmissions() {
  try {
    const data = await api(`/api/submissions/${encodeURIComponent(state.slug)}`);
    state.submissions = data.submissions || [];
    const tab = $('[data-tab="history"]');
    if (tab) tab.textContent = `提交记录 ${state.submissions.length ? `(${state.submissions.length})` : ""}`;
    if (state.tab === "history") renderProblemBody();
  } catch (_) { /* 忽略 */ }
}

async function loadSubmission(id) {
  try {
    const data = await api(`/api/submission/${encodeURIComponent(state.slug)}/${id}`);
    state.code = data.submission.source;
    const code = $("#code");
    code.value = state.code;
    updateGutter();
    saveDraft(state.slug, state.code);
    toast("已载入这次提交的代码");
  } catch (err) {
    toast(err.message, true);
  }
}

async function viewSubmission(id) {
  try {
    const data = await api(`/api/submission/${encodeURIComponent(state.slug)}/${id}`);
    state.lastResult = data.submission;
    renderResult({ kind: "submit", result: data.submission });
    toast("已显示这次提交的评测结果");
  } catch (err) {
    toast(err.message, true);
  }
}

/* ------------------------------------------------------------------ */
/* 结果渲染                                                            */
/* ------------------------------------------------------------------ */

function renderResult(payload) {
  const box = $("#result");
  if (!box) return;
  if (!payload) {
    box.innerHTML = `
      <div class="result-empty">
        <span class="big">⌘</span>
        写好代码后点「提交评测」，<br>这里会显示每个测试点的结果。
      </div>`;
    return;
  }
  const record = payload.result;
  const v = record.verdict;
  const passed = record.passed ?? (record.tests || []).filter((t) => t.verdict === "AC").length;
  const total = record.total ?? (record.tests || []).length;
  const totalScore = state.problem?.total_score ?? 100;
  const score = record.score ?? 0;
  const tests = record.tests || [];
  const failed = tests.find((t) => t.verdict !== "AC" && t.verdict !== "SKIP");

  const chips = tests.map((t) => `
    <span class="test-chip ${t.verdict.toLowerCase()} ${t.verdict === "SKIP" ? "skip" : ""}"
      title="${escapeHtml(t.message || "")}">${t.index}</span>`).join("");

  let detail = "";
  if (v === "CE") {
    detail = `
      <pre class="compile-log">${escapeHtml(record.compile_log || "（编译器没有输出）")}</pre>
      <div class="ce-tip">小贴士：先看第一条错误，位置通常就在它上面一行；别忘了每行语句末尾的分号，以及 <code>#include &lt;stdio.h&gt;</code>。</div>`;
  } else if (failed) {
    detail = `
      <div class="detail-block">
        <div class="detail-title">测试点 ${failed.index} · ${escapeHtml(failed.message || VERDICT_TEXT[failed.verdict])}</div>
        <div class="detail-title" style="margin-top:8px">输入数据</div>
        <pre class="detail-pre">${escapeHtml(failed.input || "（无）")}</pre>
        <div class="diff-cols" style="margin-top:10px">
          <div>
            <div class="detail-title">期望输出</div>
            <pre class="detail-pre">${escapeHtml(failed.expected || "（无）")}</pre>
          </div>
          <div>
            <div class="detail-title">你的输出</div>
            <pre class="detail-pre">${escapeHtml(failed.actual || "（无输出）")}</pre>
          </div>
        </div>
        ${failed.stderr ? `<div class="detail-title" style="margin-top:10px">stderr</div>
          <pre class="detail-pre">${escapeHtml(failed.stderr)}</pre>` : ""}
      </div>`;
  } else if (v === "AC") {
    detail = `
      <div class="detail-block">
        <div class="detail-title">全部 ${total} 个测试点通过</div>
        <div class="compare"><span class="ok">✓</span> 代码已保存在本机，可随时回看提交记录。</div>
      </div>`;
  } else {
    detail = `<div class="detail-block"><div class="detail-title">${escapeHtml(failed?.message || "")}</div></div>`;
  }

  box.innerHTML = `
    <div class="verdict-banner">
      <div class="verdict-badge v-${v}">${VERDICT_ICON[v] || "?"}</div>
      <div class="verdict-main">
        <div class="verdict-title">${VERDICT_TEXT[v] || v}</div>
        <div class="verdict-sub">通过 ${passed}/${total} 个测试点 · 最慢 ${record.max_time_ms || 0} ms${record.created_at ? " · " + escapeHtml(record.created_at.replace("T", " ")) : ""}</div>
      </div>
      <div class="score-ring"><b>${score}</b><span> / ${totalScore} 分</span></div>
    </div>
    ${tests.length ? `<div class="test-grid">${chips}</div>` : ""}
    ${detail}
  `;
}

/* ------------------------------------------------------------------ */
/* 初始化                                                              */
/* ------------------------------------------------------------------ */

function applyTheme() {
  let theme = "light";
  try { theme = localStorage.getItem("coj:theme") || "light"; } catch (_) { /* ignore */ }
  document.documentElement.dataset.theme = theme;
}

async function openSolutions() {
  if (state.busy) return;
  if (location.hash !== "#solutions") history.replaceState(null, "", "#solutions");
  const main = $("#main");
  main.innerHTML = `<div class="scroll-area"><p style="color:var(--text-faint)">正在加载题解…</p></div>`;
  try {
    const data = await api("/api/solutions");
    main.innerHTML = `
      <div class="solutions-view">
        <div class="solutions-head">
          <button class="mini-btn" id="backToProblem">← 返回题目</button>
          <span class="solutions-title">${escapeHtml(data.title)}</span>
        </div>
        <div class="scroll-area" id="solutionsBody">
          <article class="statement">${md(data.markdown)}</article>
        </div>
      </div>`;
    $("#backToProblem").addEventListener("click", () => {
      if (state.slug && state.problem) {
        history.replaceState(null, "", "#" + state.slug);
        renderProblem();
      } else {
        openProblem("a01-a-plus-b");
      }
    });
    $("#solutionsBody").scrollTop = 0;
  } catch (err) {
    toast(err.message, true);
    main.innerHTML = `<div class="scroll-area"><p style="color:var(--red)">${escapeHtml(err.message)}</p></div>`;
  }
}

function bindGlobal() {
  $("#themeToggle").addEventListener("click", () => {
    const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem("coj:theme", next); } catch (_) { /* ignore */ }
  });

  const solutionsBtn = $("#openSolutions");
  if (solutionsBtn) solutionsBtn.addEventListener("click", openSolutions);

  $("#search").addEventListener("input", (e) => {
    state.search = e.target.value;
    renderSidebar();
  });

  $$("#filters .chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      state.filter = chip.dataset.filter;
      $$("#filters .chip").forEach((c) => c.classList.toggle("active", c === chip));
      renderSidebar();
    });
  });

  $("#resetProgress").addEventListener("click", async () => {
    if (!confirm("确定清空本机所有做题进度吗？提交记录仍会保留在 data 目录里。")) return;
    try {
      await api("/api/reset", { method: "POST", body: JSON.stringify({ confirm: true }) });
      const meta = await api("/api/meta");
      state.progress = meta.progress;
      renderTop();
      renderSidebar();
      renderWelcomeStats();
      toast("进度已重置");
    } catch (err) {
      toast(err.message, true);
    }
  });

  window.addEventListener("hashchange", () => {
    const slug = location.hash.replace(/^#/, "");
    if (slug === "solutions") { openSolutions(); return; }
    if (slug && slug !== state.slug) openProblem(slug);
  });
}

async function init() {
  bindGlobal();
  applyTheme();
  try {
    const meta = await api("/api/meta");
    state.chapters = meta.chapters || [];
    state.progress = meta.progress || { accepted: {}, attempts: {}, history: [] };
    state.gcc = meta.gcc || "";
  } catch (err) {
    $("#main").innerHTML = `<div class="scroll-area"><p style="color:var(--red)">${escapeHtml(err.message)}</p></div>`;
    return;
  }
  renderTop();
  renderSidebar();
  renderWelcomeStats();
  const slug = location.hash.replace(/^#/, "");
  if (slug === "solutions") openSolutions();
  else if (slug) openProblem(slug);
}

init();

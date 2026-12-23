"""题库加载、校验与对外公开信息组装。

题库目录结构：

    problems/<chapter>/
        notes.md            本章知识点总结（Markdown）
        <slug>/
            meta.json       题目元数据（标题、难度、题型、规范、数据范围、测试点构成……）
            statement.md    题面正文（Markdown，可含 LaTeX）
            solution.cpp    标准程序（完整程序或函数题的标准用户实现）
            harness.cpp     仅函数题：判题驱动，#include "user.hpp"
            gen.py          测试数据生成器，暴露 generate() -> [(name, input), ...]
            tests/          生成的测试数据 001.in / 001.ans / manifest.json
            brute.py        可选：Python 暴力解，用于交叉验证参考答案
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEM_ROOT = ROOT / "problems"
DATA_ROOT = ROOT / "data"

USER_CODE_BEGIN = "// >>> BEGIN USER CODE"
USER_CODE_END = "// <<< END USER CODE"

DIFFICULTY_TEXT = {1: "入门", 2: "基础", 3: "进阶", 4: "挑战", 5: "综合"}
CHAPTERS = [
    ("basics", "从 C 到 C++：基础过渡", "iostream、std::string、函数重载、默认参数、范围 for 与命名空间。"),
    ("reference", "引用与 const", "左值引用、const 引用、指针引用（替代二级指针）与 const 修饰位置。"),
    ("memory", "new / delete 与动态内存", "new/delete[]、二维动态数组、手写动态数组与链表内存管理。"),
    ("class", "类与对象", "封装、初始化列表、this 指针、static 成员、三法则与运算符重载。"),
    ("inherit", "继承与多态", "虚函数、基类指针、纯虚函数与虚析构、构造析构顺序与 dynamic_cast。"),
    ("stl", "STL 与模板入门", "vector、sort+lambda、map、泛型迭代器模板、类模板与优先队列。"),
    ("smart", "智能指针与移动语义", "unique_ptr、shared_ptr、weak_ptr 打破循环引用与右值引用/移动语义。"),
]
CHAPTER_NAMES = {key: name for key, name, _ in CHAPTERS}
CHAPTER_ORDER = {key: i for i, (key, _, _) in enumerate(CHAPTERS)}


class ProblemError(Exception):
    """题库结构不合法。"""


def _parse_test_spec(spec) -> list[int]:
    """把 "1-3" / 3 / [1,2,5] 统一成测试点编号列表。"""
    if isinstance(spec, int):
        return [spec]
    if isinstance(spec, list):
        out: list[int] = []
        for item in spec:
            out.extend(_parse_test_spec(item))
        return out
    if isinstance(spec, str):
        spec = spec.strip()
        if re.fullmatch(r"\d+", spec):
            return [int(spec)]
        m = re.fullmatch(r"(\d+)\s*-\s*(\d+)", spec)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            if a > b:
                raise ProblemError(f"测试点范围写反了: {spec}")
            return list(range(a, b + 1))
        raise ProblemError(f"无法解析的测试点范围: {spec!r}")
    raise ProblemError(f"无法解析的测试点范围: {spec!r}")


class Problem:
    """一道题目的全部元数据与测试点信息。"""

    def __init__(self, path: Path):
        self.path = path
        self.slug = path.name
        self.raw = json.loads((path / "meta.json").read_text(encoding="utf-8"))
        self.chapter = self.raw.get("chapter") or path.parent.name
        self.id = self.raw.get("id") or self.slug
        self.title = self.raw["title"]
        self.difficulty = int(self.raw.get("difficulty", 2))
        self.mode = self.raw.get("mode", "full")
        self.tags = list(self.raw.get("tags", []))
        self.summary = self.raw.get("summary", "")
        self.knowledge = list(self.raw.get("knowledge", []))
        self.interface = self.raw.get("interface", "")
        self.forbid = list(self.raw.get("forbid", []))
        self.require = list(self.raw.get("require", []))
        self.constraints = list(self.raw.get("constraints", []))
        self.out_of_scope = list(self.raw.get("out_of_scope", []))
        self.hints = list(self.raw.get("hints", []))
        self.starter_code = self.raw.get("starter_code", "")
        self.time_limit_ms = int(self.raw.get("time_limit_ms", 1000))
        self.memory_limit_mb = int(self.raw.get("memory_limit_mb", 256))
        self.checker = self.raw.get("checker", "tokens")
        self.test_plan = list(self.raw.get("test_plan", []))
        self.samples = list(self.raw.get("samples", []))
        self.order = int(self.raw.get("order", 0))
        self.statement = (path / "statement.md").read_text(encoding="utf-8")
        self.test_dir = path / "tests"
        self.solution_path = path / "solution.cpp"
        self.harness_path = path / "harness.cpp"
        self.gen_path = path / "gen.py"
        self.brute_path = path / "brute.py"

    # ---------- 测试点 ----------

    @property
    def expanded_plan(self) -> list[dict]:
        """把 test_plan 展开成每个测试点一条记录。"""
        out: list[dict] = []
        for group in self.test_plan:
            nums = _parse_test_spec(group.get("tests", []))
            score = int(group.get("score", 0))
            for n in nums:
                out.append(
                    {
                        "index": n,
                        "scale": group.get("scale", ""),
                        "note": group.get("note", ""),
                        "score": score,
                    }
                )
        return sorted(out, key=lambda t: t["index"])

    @property
    def test_count(self) -> int:
        return len(self.expanded_plan)

    @property
    def total_score(self) -> int:
        return sum(t["score"] for t in self.expanded_plan)

    def load_tests(self) -> list[dict]:
        """读取测试数据文件。"""
        tests = []
        for item in self.expanded_plan:
            idx = item["index"]
            in_path = self.test_dir / f"{idx:03d}.in"
            ans_path = self.test_dir / f"{idx:03d}.ans"
            tests.append(
                {
                    **item,
                    "input_path": in_path,
                    "answer_path": ans_path,
                    "ready": in_path.exists() and ans_path.exists(),
                }
            )
        return tests

    def test_manifest(self) -> list[dict]:
        manifest_path = self.test_dir / "manifest.json"
        if manifest_path.exists():
            return json.loads(manifest_path.read_text(encoding="utf-8"))
        return self.expanded_plan

    # ---------- 对外信息 ----------

    def editor_template(self) -> str:
        """生成编辑器默认代码：函数题自动拼入去除了 memcheck 的完整 main 模板，方便直接复制到 VS Code 调试。"""
        if self.mode != "function" or not self.harness_path.exists():
            return self.starter_code
        text = self.harness_path.read_text(encoding="utf-8").replace("\r\n", "\n")
        # 1. 移除仅在 OJ memcheck 下生效的额外检查块
        text = re.sub(
            r"(?ms)^[ \t]*#ifdef\s+CPP_OJ_MEMCHECK_HPP\b.*?^[ \t]*#endif[^\n]*\n?",
            "",
            text,
        )
        # 2. 替换 memcheck.hpp 引用为提示注释
        text = re.sub(
            r'(?m)^[ \t]*#include\s+"memcheck\.hpp"[ \t]*$',
            "// 提交到 OJ 判题时会自动启用内存检查（本地 VS Code 可直接编译运行）",
            text,
        )
        # 3. 移除 memcheck::Scope 声明与标准泄漏检查块
        text = re.sub(r"(?m)^[ \t]*memcheck::Scope\s+\w+\s*;\s*\n", "", text)
        text = re.sub(
            r"(?ms)^[ \t]*long long leaked = \w+\.leaked\(\);\s*\n"
            r"[ \t]*if \(leaked != 0\) \{[^}]*\}\s*\n",
            "",
            text,
        )
        # 4. 将 #include "user.hpp" 替换为带标记的补全区
        body = self.starter_code.strip("\n")
        block = (
            "// ========== 请在下方 BEGIN 与 END 之间补全代码（勿修改其他部分） ==========\n"
            f"{USER_CODE_BEGIN}\n"
            f"{body}\n"
            f"{USER_CODE_END}"
        )
        text = re.sub(
            r'(?m)^[ \t]*#include\s+"user\.hpp"[ \t]*$',
            lambda _: block,
            text,
            count=1,
        )
        text = re.sub(r"\n{3,}", "\n\n", text)
        if not text.endswith("\n"):
            text += "\n"
        return text

    def public(self) -> dict:
        forbid_msgs = [r.get("message", "") for r in self.forbid if isinstance(r, dict) and r.get("message")]
        require_msgs = [r.get("message", "") for r in self.require if isinstance(r, dict) and r.get("message")]
        return {
            "slug": self.slug,
            "id": self.id,
            "chapter": self.chapter,
            "chapter_name": CHAPTER_NAMES.get(self.chapter, self.chapter),
            "title": self.title,
            "difficulty": self.difficulty,
            "difficulty_text": DIFFICULTY_TEXT.get(self.difficulty, "未知"),
            "mode": self.mode,
            "tags": self.tags,
            "summary": self.summary,
            "knowledge": self.knowledge,
            "interface": self.interface,
            "forbid": forbid_msgs,
            "require": require_msgs,
            "constraints": self.constraints,
            "out_of_scope": self.out_of_scope,
            "hints": self.hints,
            "starter_code": self.editor_template(),
            "time_limit_ms": self.time_limit_ms,
            "memory_limit_mb": self.memory_limit_mb,
            "checker": self.checker,
            "checker_text": checker_text(self.checker),
            "test_plan": [
                {"range": _range_text([t["index"] for t in group_tests]), "scale": group_tests[0]["scale"],
                 "score": group_tests[0]["score"], "note": group_tests[0]["note"]}
                for group_tests in _group_by(self.expanded_plan)
            ],
            "tests": [{"index": t["index"], "scale": t["scale"], "score": t["score"]} for t in self.expanded_plan],
            "test_count": self.test_count,
            "total_score": self.total_score,
            "statement": self.statement,
            "samples": self.samples,
            "order": self.order,
        }

    def brief(self) -> dict:
        return {
            "slug": self.slug,
            "chapter": self.chapter,
            "chapter_name": CHAPTER_NAMES.get(self.chapter, self.chapter),
            "title": self.title,
            "difficulty": self.difficulty,
            "difficulty_text": DIFFICULTY_TEXT.get(self.difficulty, "未知"),
            "mode": self.mode,
            "tags": self.tags,
            "summary": self.summary,
            "test_count": self.test_count,
            "total_score": self.total_score,
            "order": self.order,
        }

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Problem {self.slug}>"


def _group_by(tests: list[dict]) -> list[list[dict]]:
    groups: list[list[dict]] = []
    for t in tests:
        if groups and groups[-1][0]["scale"] == t["scale"] and groups[-1][0]["score"] == t["score"] \
                and groups[-1][-1]["index"] + 1 == t["index"]:
            groups[-1].append(t)
        else:
            groups.append([t])
    return groups


def _range_text(nums: list[int]) -> str:
    if not nums:
        return ""
    if len(nums) == 1:
        return str(nums[0])
    return f"{nums[0]}-{nums[-1]}"


def checker_text(checker: str) -> str:
    if checker == "exact":
        return "严格逐字节比对（含空格与换行）"
    if checker.startswith("float"):
        eps = checker.split(":", 1)[1] if ":" in checker else "1e-6"
        return f"浮点数比对，误差不超过 {eps}"
    return "忽略行末空格与多余空行的逐词比对"


def validate(problem: Problem, check_files: bool = True) -> list[str]:
    """返回问题列表；空列表表示合法。"""
    errors: list[str] = []
    if problem.chapter not in CHAPTER_NAMES:
        errors.append(f"未知章节 {problem.chapter!r}")
    if problem.mode not in ("full", "function"):
        errors.append(f"未知题型 mode={problem.mode!r}，应为 full 或 function")
    if not 1 <= problem.difficulty <= 5:
        errors.append(f"难度应在 1-5，实际 {problem.difficulty}")
    for kind, rules in (("forbid", problem.forbid), ("require", problem.require)):
        for i, rule in enumerate(rules, 1):
            if not isinstance(rule, dict) or not rule.get("pattern"):
                errors.append(f"{kind}[{i}] 缺少 pattern")
                continue
            try:
                re.compile(rule["pattern"])
            except re.error as exc:
                errors.append(f"{kind}[{i}] 正则无效 ({rule['pattern']!r}): {exc}")
    plan = problem.expanded_plan
    if not plan:
        errors.append("test_plan 为空")
    nums = [t["index"] for t in plan]
    if nums != list(range(1, len(nums) + 1)):
        errors.append(f"测试点编号必须从 1 连续编号，实际 {nums}")
    if plan and problem.total_score != 100:
        errors.append(f"测试点总分应为 100，实际 {problem.total_score}")
    for t in plan:
        if t["score"] <= 0:
            errors.append(f"测试点 {t['index']} 分值必须为正")
        if not t["scale"]:
            errors.append(f"测试点 {t['index']} 缺少数据规模说明")
    if not problem.samples:
        errors.append("至少需要一个样例")
    if check_files:
        if not problem.solution_path.exists():
            errors.append("缺少 solution.cpp")
        if problem.mode == "function" and not problem.harness_path.exists():
            errors.append("函数题缺少 harness.cpp")
        if not problem.gen_path.exists():
            errors.append("缺少 gen.py")
        missing = [t["index"] for t in problem.load_tests() if not t["ready"]]
        if missing:
            errors.append(f"测试数据缺失: {missing}")
    return errors


class Bank:
    """题库索引。"""

    def __init__(self, root: Path = PROBLEM_ROOT):
        self.root = root
        self.problems: dict[str, Problem] = {}
        self.load()

    def load(self) -> None:
        self.problems.clear()
        if not self.root.exists():
            return
        for chapter_key, _, _ in CHAPTERS:
            chapter_dir = self.root / chapter_key
            if not chapter_dir.exists():
                continue
            for path in sorted(chapter_dir.iterdir()):
                if not path.is_dir() or not (path / "meta.json").exists():
                    continue
                problem = Problem(path)
                if problem.slug in self.problems:
                    raise ProblemError(f"题目 slug 重复: {problem.slug}")
                self.problems[problem.slug] = problem
        for p in self.problems.values():
            p.raw.setdefault("order", 0)

    def sorted(self, chapter: str | None = None) -> list[Problem]:
        items = [p for p in self.problems.values() if chapter is None or p.chapter == chapter]
        return sorted(items, key=lambda p: (CHAPTER_ORDER.get(p.chapter, 99), p.order, p.slug))

    def get(self, slug: str) -> Problem:
        if slug not in self.problems:
            raise KeyError(f"没有这道题: {slug}")
        return self.problems[slug]

    def notes(self, chapter_key: str) -> str | None:
        path = self.root / chapter_key / "notes.md"
        if not path.is_file():
            return None
        return path.read_text(encoding="utf-8")

    def chapters(self) -> list[dict]:
        out = []
        for key, name, desc in CHAPTERS:
            items = self.sorted(key)
            out.append(
                {
                    "key": key,
                    "name": name,
                    "desc": desc,
                    "has_notes": (self.root / key / "notes.md").is_file(),
                    "count": len(items),
                    "problems": [p.brief() for p in items],
                }
            )
        return out


def load_generator(problem: Problem):
    """导入并返回题目的 gen.py 模块。"""
    spec = importlib.util.spec_from_file_location(f"gen_{problem.slug.replace('-', '_')}", problem.gen_path)
    if spec is None or spec.loader is None:
        raise ProblemError(f"无法加载生成器 {problem.gen_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module

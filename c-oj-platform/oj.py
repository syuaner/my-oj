#!/usr/bin/env python3
"""C-OJ 命令行入口。

常用命令：
    python oj.py                     启动网页版判题平台
    python oj.py list                列出题库
    python oj.py run <slug> a.c      用命令行判一道题
    python oj.py check               全量自检（编译标准程序 + 跑测试）
    python oj.py check --rebuild     重新生成测试数据并自检
    python oj.py add <slug> --chapter pointer --title 标题
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    # 控制台走系统默认编码；被重定向/管道读取时统一用 UTF-8，避免中文乱码
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    else:
        sys.stdout.reconfigure(errors="replace")
        sys.stderr.reconfigure(errors="replace")

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from ojcore import judge  # noqa: E402
from ojcore.problems import Bank, CHAPTER_NAMES, CHAPTERS, DIFFICULTY_TEXT, Problem, ProblemError, validate  # noqa: E402

DATA_TMP = ROOT / "data" / "tmp"


# --------------------------------------------------------------------------
# list / stats
# --------------------------------------------------------------------------

def cmd_list(args) -> int:
    bank = Bank()
    total = 0
    for chapter in bank.chapters():
        print(f"\n[{chapter['name']}] {chapter['desc']}  ({chapter['count']} 题)")
        for p in chapter["problems"]:
            total += 1
            print(f"  {p['slug']:<34} {p['difficulty_text']:<3}  {p['title']}  "
                  f"({p['test_count']} 个测试点)")
    print(f"\n共 {total} 题。")
    return 0


def cmd_stats(args) -> int:
    bank = Bank()
    total = sum(p.test_count for p in bank.problems.values())
    print(f"题目: {len(bank.problems)} 道，测试点: {total} 个")
    for key, name, _ in CHAPTERS:
        items = bank.sorted(key)
        if items:
            diff = [p.difficulty for p in items]
            print(f"  {name}: {len(items)} 题, 难度 {min(diff)}-{max(diff)}")
    print(f"编译器: {judge.gcc_version() or '未找到 gcc'}")
    return 0


# --------------------------------------------------------------------------
# run
# --------------------------------------------------------------------------

def cmd_run(args) -> int:
    bank = Bank()
    try:
        problem = bank.get(args.slug)
    except KeyError:
        print(f"没有这道题: {args.slug}")
        return 2
    source = Path(args.file).read_text(encoding="utf-8")
    if args.test:
        indexes = [t["index"] for t in problem.load_tests()]
        if args.test not in indexes:
            print(f"没有测试点 {args.test}（可用 1-{len(indexes)}）")
            return 2
    started = time.time()
    result = judge.judge(problem, source, only_index=args.test or None)
    print(f"结果: {result['verdict']}  得分 {result['score']}/{result['total_score']}  "
          f"通过 {result['passed']}/{result['total']}  "
          f"最慢 {result['max_time_ms']} ms  总耗时 {time.time() - started:.2f}s")
    if result["verdict"] == "CE":
        print(result["compile_log"])
        return 1
    for item in result["tests"]:
        line = f"  测试点 {item['index']}: {item['verdict']}  {item['time_ms']} ms  {item['message']}"
        print(line)
        if item["verdict"] in ("WA", "RE", "OLE") and args.verbose:
            print("    输入:", item["input"][:300].replace("\n", " | "))
            print("    期望:", item["expected"][:300].replace("\n", " | "))
            print("    实际:", item["actual"][:300].replace("\n", " | "))
            if item["stderr"]:
                print("    stderr:", item["stderr"][:300])
    return 0 if result["verdict"] == "AC" else 1


# --------------------------------------------------------------------------
# check
# --------------------------------------------------------------------------

def check_problem(problem: Problem, rebuild: bool, verbose: bool) -> list[str]:
    """自检单题；返回错误信息列表。"""
    errors = validate(problem, check_files=False)
    if errors:
        return errors
    if rebuild or not problem.load_tests()[0]["ready"]:
        ok, log = build_tests(problem, verbose)
        if not ok:
            return [f"测试数据生成失败: {log}"]

    errors.extend(_check_samples(problem))

    tests = problem.load_tests()
    workdir = judge.make_workdir(_ensure_tmp(), "check_")
    try:
        source = problem.solution_path.read_text(encoding="utf-8")
        ok, log = judge.compile_c(source, workdir)
        if not ok:
            return errors + [f"标准程序编译失败:\n{log}"]
        exe = workdir / "main.exe"
        for test in tests:
            run = judge.run_process(exe, test["input_path"], workdir,
                                    max(3000, problem.time_limit_ms * 3), 512, tag=f"c{test['index']}")
            if run["verdict"] != "OK":
                errors.append(f"测试点 {test['index']}: 标准程序 {run['verdict']} {run['message']}")
                continue
            expected = test["answer_path"].read_text(encoding="utf-8")
            same, detail = judge.compare(expected, run["stdout"], problem.checker)
            if not same:
                errors.append(f"测试点 {test['index']}: 标准程序输出与 .ans 不一致 — {detail}")
        errors.extend(_check_brute(problem, workdir))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)
    return errors


def _check_samples(problem: Problem) -> list[str]:
    errors = []
    source = problem.solution_path.read_text(encoding="utf-8")
    for i, sample in enumerate(problem.samples, 1):
        run = judge.run_custom(problem, source, sample["input"])
        if run["verdict"] != "OK":
            errors.append(f"样例 {i}: 标准程序运行失败 {run['verdict']} {run.get('message', '')}")
            continue
        same, detail = judge.compare(sample["output"], run["stdout"], problem.checker)
        if not same:
            errors.append(f"样例 {i}: 样例输出与标准程序不一致 — {detail}")
    return errors


def _check_brute(problem: Problem, workdir: Path) -> list[str]:
    """如果题目带了 brute.py，就用暴力解交叉验证测试数据。"""
    if not problem.brute_path.exists():
        return []
    import importlib.util

    spec = importlib.util.spec_from_file_location(f"brute_{problem.slug}", problem.brute_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    solve = getattr(module, "solve", None)
    if solve is None:
        return [f"{problem.brute_path.name} 缺少 solve(text) 函数"]
    errors = []
    for test in problem.load_tests():
        text = test["input_path"].read_text(encoding="utf-8")
        if len(text) > 40000:
            continue
        try:
            expected = solve(text)
        except Exception as exc:  # 暴力解自身不支持该规模
            if "skip" in str(exc).lower():
                continue
            errors.append(f"测试点 {test['index']}: brute.py 运行异常 {exc}")
            continue
        answer = test["answer_path"].read_text(encoding="utf-8")
        same, detail = judge.compare(expected, answer, problem.checker)
        if not same:
            errors.append(f"测试点 {test['index']}: 暴力解与标准答案不一致 — {detail}")
    return errors


def build_tests(problem: Problem, verbose: bool = False) -> tuple[bool, str]:
    """运行 gen.py 生成输入，用标准程序生成答案。"""
    from ojcore.problems import load_generator

    module = load_generator(problem)
    if not hasattr(module, "generate"):
        return False, "gen.py 缺少 generate() 函数"
    cases = module.generate()
    normalized = []
    for item in cases:
        if isinstance(item, dict):
            normalized.append((item.get("name", ""), item["input"]))
        elif isinstance(item, (tuple, list)) and len(item) >= 2:
            normalized.append((item[0], item[1]))
        else:
            normalized.append(("", str(item)))
    if len(normalized) != problem.test_count:
        return False, f"生成 {len(normalized)} 个测试点，但 test_plan 声明 {problem.test_count} 个"
    plan = problem.expanded_plan
    test_dir = problem.test_dir
    if test_dir.exists():
        shutil.rmtree(test_dir)
    test_dir.mkdir(parents=True, exist_ok=True)
    for i, (_, text) in enumerate(normalized, 1):
        text = text.replace("\r\n", "\n")
        if text and not text.endswith("\n"):
            text += "\n"
        (test_dir / f"{i:03d}.in").write_text(text, encoding="utf-8", newline="\n")

    workdir = judge.make_workdir(_ensure_tmp(), "build_")
    try:
        ok, log = judge.compile_c(problem.solution_path.read_text(encoding="utf-8"), workdir)
        if not ok:
            return False, f"标准程序编译失败:\n{log}"
        exe = workdir / "main.exe"
        for i, (name, _) in enumerate(normalized, 1):
            in_path = test_dir / f"{i:03d}.in"
            run = judge.run_process(exe, in_path, workdir,
                                    max(3000, problem.time_limit_ms * 5), 512, tag=f"g{i}")
            if run["verdict"] != "OK":
                return False, (f"标准程序在测试点 {i} 运行失败: {run['verdict']} {run['message']}\n"
                               f"输入: {in_path.read_text(encoding='utf-8')[:300]}")
            answer = run["stdout"].replace("\r\n", "\n")
            if answer and not answer.endswith("\n"):
                answer += "\n"
            (test_dir / f"{i:03d}.ans").write_text(answer, encoding="utf-8", newline="\n")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    manifest = []
    for i, (name, _) in enumerate(normalized, 1):
        item = plan[i - 1]
        manifest.append({
            "index": i,
            "name": name or f"测试点 {i}",
            "scale": item["scale"],
            "score": item["score"],
        })
    (test_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return True, ""


def cmd_check(args) -> int:
    bank = Bank()
    problems = bank.sorted()
    if args.slug:
        problems = [bank.get(args.slug)]
    failed = 0
    started = time.time()
    for i, problem in enumerate(problems, 1):
        t0 = time.time()
        try:
            errors = check_problem(problem, args.rebuild, args.verbose)
        except Exception as exc:  # noqa: BLE001
            errors = [f"自检异常: {exc}"]
        status = "OK  " if not errors else "FAIL"
        print(f"[{i:>2}/{len(problems)}] {status} {problem.slug:<34} "
              f"{problem.test_count:>2} 个测试点  {time.time() - t0:.1f}s", flush=True)
        if errors:
            failed += 1
            for err in errors:
                for line in str(err).splitlines():
                    print("      " + line[:200])
    print(f"\n自检完成: {len(problems) - failed}/{len(problems)} 通过，耗时 {time.time() - started:.1f}s")
    return 0 if failed == 0 else 1


def _ensure_tmp() -> Path:
    DATA_TMP.mkdir(parents=True, exist_ok=True)
    return DATA_TMP


# --------------------------------------------------------------------------
# add
# --------------------------------------------------------------------------

META_TEMPLATE = {
    "chapter": "pointer",
    "order": 0,
    "title": "新题目",
    "difficulty": 2,
    "tags": [],
    "summary": "",
    "time_limit_ms": 1000,
    "memory_limit_mb": 256,
    "checker": "tokens",
    "constraints": ["所有输入均为整数，且不超过 int 范围"],
    "out_of_scope": ["保证输入合法，不需要处理格式错误的数据"],
    "hints": [],
    "starter_code": "#include <stdio.h>\n\nint main(void) {\n    \n    return 0;\n}\n",
    "test_plan": [
        {"tests": "1-2", "scale": "样例与极小数据", "score": 10},
        {"tests": "3-5", "scale": "中等规模", "score": 10},
        {"tests": "6-10", "scale": "最大规模", "score": 10},
    ],
    "samples": [{"input": "1\n", "output": "1\n"}],
}

STATEMENT_TEMPLATE = """# {title}

## 题目描述

在这里写题目背景与要求。
"""

GEN_TEMPLATE = '''"""测试数据生成器：返回 [(名称, 输入文本), ...]，数量必须与 meta.json 的 test_plan 一致。"""

import random


def generate():
    rng = random.Random(20260101)
    cases = []
    cases.append(("样例", "1\\n"))
    for _ in range(9):
        cases.append(("随机数据", str(rng.randint(1, 100)) + "\\n"))
    return cases
'''

SOLUTION_TEMPLATE = """#include <stdio.h>

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    printf("%d\\n", n);
    return 0;
}
"""


def cmd_add(args) -> int:
    chapter = args.chapter
    if chapter not in CHAPTER_NAMES:
        print(f"章节必须是 {list(CHAPTER_NAMES)} 之一")
        return 2
    slug = args.slug
    target = ROOT / "problems" / chapter / slug
    if target.exists():
        print(f"目录已存在: {target}")
        return 2
    target.mkdir(parents=True)
    meta = dict(META_TEMPLATE)
    meta["chapter"] = chapter
    meta["title"] = args.title
    meta["order"] = args.order
    meta["difficulty"] = args.difficulty
    (target / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n",
                                      encoding="utf-8")
    (target / "statement.md").write_text(
        STATEMENT_TEMPLATE.format(title=args.title), encoding="utf-8")
    (target / "gen.py").write_text(GEN_TEMPLATE, encoding="utf-8")
    (target / "solution.c").write_text(SOLUTION_TEMPLATE, encoding="utf-8")
    print(f"已创建题目骨架: {target}")
    print("接下来：编辑 meta.json / statement.md / solution.c / gen.py，然后运行")
    print(f"  python oj.py check --slug {slug} --rebuild")
    return 0


# --------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="C-OJ 本地判题平台")
    parser.set_defaults(host="127.0.0.1", port=8081)
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("list", help="列出题库")
    sub.add_parser("stats", help="题库统计")
    serve_p = sub.add_parser("serve", help="启动网页服务（默认）")
    serve_p.add_argument("--host", default="127.0.0.1")
    serve_p.add_argument("--port", type=int, default=8081)

    run_p = sub.add_parser("run", help="命令行判题")
    run_p.add_argument("slug")
    run_p.add_argument("file")
    run_p.add_argument("--test", type=int, default=0, help="只跑指定测试点")
    run_p.add_argument("-v", "--verbose", action="store_true")

    check_p = sub.add_parser("check", help="题库自检")
    check_p.add_argument("--slug", default="")
    check_p.add_argument("--rebuild", action="store_true", help="重新生成测试数据")
    check_p.add_argument("-v", "--verbose", action="store_true")

    add_p = sub.add_parser("add", help="新建题目骨架")
    add_p.add_argument("slug")
    add_p.add_argument("--chapter", default="pointer")
    add_p.add_argument("--title", default="新题目")
    add_p.add_argument("--difficulty", type=int, default=2)
    add_p.add_argument("--order", type=int, default=99)

    args = parser.parse_args(argv)
    command = args.command or "serve"
    try:
        if command == "list":
            return cmd_list(args)
        if command == "stats":
            return cmd_stats(args)
        if command == "run":
            return cmd_run(args)
        if command == "check":
            return cmd_check(args)
        if command == "add":
            return cmd_add(args)
        if command == "serve":
            from ojcore.server import serve
            serve(args.host, args.port)
            return 0
        parser.print_help()
        return 2
    except ProblemError as exc:
        print(f"题库错误: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

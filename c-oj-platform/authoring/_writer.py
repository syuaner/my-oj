"""把 authoring 目录里的题目规格写成 problems/<chapter>/<slug>/ 结构。

规格字段：

    chapter, slug, order, title, difficulty, tags, summary,
    constraints, out_of_scope, hints, time_limit_ms, checker,
    samples, scales（5 段测试点规模说明）, statement, solution, gen,
    brute（可选）, starter（可选）

测试点统一为 10 个，每个 10 分：1 样例；2-3 小/边界；4-6 随机；
7-9 较大规模；10 最大规模或特殊构造。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEM_ROOT = ROOT / "problems"

DEFAULT_STARTER = """#include <stdio.h>

int main(void) {
    /* 在这里写代码 */
    return 0;
}
"""


def plan_from_scales(scales: list[str]) -> list[dict]:
    assert len(scales) == 5, scales
    ranges = ["1", "2-3", "4-6", "7-9", "10"]
    return [
        {"tests": r, "scale": s, "score": 10}
        for r, s in zip(ranges, scales)
    ]


def write(problem: dict) -> Path:
    chapter = problem["chapter"]
    slug = problem["slug"]
    target = PROBLEM_ROOT / chapter / slug
    target.mkdir(parents=True, exist_ok=True)

    meta = {
        "chapter": chapter,
        "order": problem["order"],
        "title": problem["title"],
        "difficulty": problem["difficulty"],
        "tags": problem.get("tags", []),
        "summary": problem.get("summary", ""),
        "time_limit_ms": problem.get("time_limit_ms", 1000),
        "memory_limit_mb": problem.get("memory_limit_mb", 256),
        "checker": problem.get("checker", "tokens"),
        "constraints": problem.get("constraints", []),
        "out_of_scope": problem.get("out_of_scope", []),
        "hints": problem.get("hints", []),
        "starter_code": problem.get("starter", DEFAULT_STARTER),
        "test_plan": plan_from_scales(problem["scales"]),
        "samples": problem["samples"],
    }
    (target / "meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (target / "statement.md").write_text(problem["statement"].strip() + "\n", encoding="utf-8")
    (target / "solution.c").write_text(problem["solution"].strip() + "\n", encoding="utf-8")
    (target / "gen.py").write_text(problem["gen"].strip() + "\n", encoding="utf-8")
    if problem.get("brute"):
        (target / "brute.py").write_text(problem["brute"].strip() + "\n", encoding="utf-8")
    elif (target / "brute.py").exists():
        (target / "brute.py").unlink()
    return target


def main(spec_paths: list[str]) -> int:
    import importlib.util

    count = 0
    for spec_path in spec_paths:
        path = Path(spec_path)
        name = f"spec_{path.stem}"
        spec = importlib.util.spec_from_file_location(name, path)
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
        for problem in module.PROBLEMS:
            target = write(problem)
            count += 1
            print(f"written {target.relative_to(ROOT)}")
    print(f"共写入 {count} 道题。")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        args = [str(p) for p in sorted((ROOT / "authoring").glob("*_spec.py"))]
    raise SystemExit(main(args))

import random


def make_case(groups):
    lines = [str(len(groups))]
    for arr in groups:
        lines.append(str(len(arr)))
        if arr:
            lines.append(" ".join(map(str, arr)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(2007)
    cases = []
    cases.append(("样例", "3\n5\n1 2 3 4 5\n4\n10 20 30 40\n0\n"))
    cases.append(("极小长度 0-3", make_case([[], [7], [1, 2], [1, 2, 3], [-5, 0, 5, 10]])))
    cases.append(("多组空与单元素", make_case([[], [10**9], [-10**9, 10**9], [], [42]])))
    for i, (t, n) in enumerate([(5, 20), (10, 100), (15, 200)], 1):
        groups = [[rng.randint(-10**9, 10**9) for _ in range(n + (k % 2))] for k in range(t)]
        cases.append((f"中等随机 #{i}", make_case(groups)))
    for i, (t, n) in enumerate([(10, 500), (10, 1500), (5, 5000)], 1):
        groups = [[rng.randint(-10**6, 10**6) for _ in range(n - (k % 2))] for k in range(t)]
        cases.append((f"较大随机 #{i}", make_case(groups)))
    groups = [[rng.randint(-10**6, 10**6) for _ in range(20000)] for _ in range(2)]
    cases.append(("最大规模", make_case(groups)))
    return cases

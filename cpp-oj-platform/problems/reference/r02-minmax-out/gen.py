import random


def make_case(groups):
    lines = [str(len(groups))]
    for arr in groups:
        lines.append(str(len(arr)))
        lines.append(" ".join(map(str, arr)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(2002)
    cases = []
    cases.append(("样例", "2\n5\n3 -2 9 0 7\n1\n42\n"))
    cases.append(("全负与单元素", make_case([[-5], [-10, -20, -3, -100], [10**9, 10**9, 10**9]])))
    cases.append(("有序与逆序", make_case([list(range(-50, 51)), list(range(100, -101, -1)), [-10**9, 10**9]])))
    for i, (t, n) in enumerate([(5, 100), (10, 200), (20, 250)], 1):
        groups = [[rng.randint(-10**9, 10**9) for _ in range(n)] for _ in range(t)]
        cases.append((f"中等随机 #{i}", make_case(groups)))
    for i, (t, n) in enumerate([(10, 2000), (20, 2500), (40, 2000)], 1):
        groups = [[rng.randint(-10**9, 10**9) for _ in range(n)] for _ in range(t)]
        cases.append((f"较大随机 #{i}", make_case(groups)))
    groups = [[rng.randint(-10**9, 10**9) for _ in range(50000)] for _ in range(4)]
    cases.append(("最大规模", make_case(groups)))
    return cases

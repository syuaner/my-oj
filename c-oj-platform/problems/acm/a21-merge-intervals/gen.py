import random


def case(rng, n, limit=10 ** 9):
    parts = [str(n)]
    for _ in range(n):
        l = rng.randint(0, limit)
        r = min(limit, l + rng.randint(0, 1000))
        parts.append("%d %d" % (l, r))
    return "\n".join(parts) + "\n"


def fixed(items):
    return "%d\n" % len(items) + "".join("%d %d\n" % (l, r) for l, r in items)


def generate():
    rng = random.Random(421)
    cases = []
    cases.append(("样例", "2\n3\n1 3\n2 5\n7 8\n2\n1 2\n3 4\n"))
    cases.append(("n = 1", "1\n1\n5 5\n"))
    cases.append(("首尾相接", "1\n" + fixed([(1, 2), (2, 3), (3, 4)])))
    cases.append(("包含与嵌套", "1\n" + fixed([(1, 10), (2, 3), (4, 5)])))
    parts = ["3\n"]
    for _ in range(3):
        parts.append(case(rng, 20, 100))
    cases.append(("随机 3 组", "".join(parts)))
    parts = ["2\n"]
    for _ in range(2):
        parts.append(case(rng, 50, 100))
    cases.append(("随机 2 组小数据", "".join(parts)))
    parts = ["3\n"]
    for _ in range(3):
        parts.append(case(rng, 1000, 10000))
    cases.append(("3 组 × n = 1000", "".join(parts)))
    parts = ["2\n"]
    for _ in range(2):
        parts.append(case(rng, 100000))
    cases.append(("2 组 × n = 100000", "".join(parts)))
    cases.append(("全部相同", "1\n" + fixed([(5, 5)] * 100)))
    cases.append(("边界坐标", "1\n" + fixed([(0, 1000000000), (1000000000, 1000000000),
                                              (0, 0), (1, 1)])))
    return cases

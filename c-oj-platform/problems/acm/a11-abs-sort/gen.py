import random


def group(rng, n):
    vals = [rng.randint(-10000, 10000) for _ in range(n)]
    return "%d %s\n" % (n, " ".join(map(str, vals)))


def block(rng, groups):
    parts = [group(rng, rng.randint(1, 100)) for _ in range(groups)]
    parts.append("0\n")
    return "".join(parts)


def generate():
    rng = random.Random(411)
    cases = []
    cases.append(("样例", "3 -1 -2 3\n4 1 -1 2 -2\n0\n"))
    cases.append(("n = 1", "1 -7\n0\n"))
    cases.append(("绝对值相同", "4 5 -5 3 -3\n0\n"))
    cases.append(("含 0 与负数", "5 0 -1 1 -10000 10000\n0\n"))
    for _ in range(3):
        cases.append(("随机 20 组", block(rng, 20)))
    cases.append(("100 组", block(rng, 100)))
    cases.append(("100 组 × n = 100", block(rng, 100)))
    cases.append(("边界值", "6 -10000 10000 -9999 9999 0 0\n0\n"))
    return cases

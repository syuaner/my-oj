import random


def block(rng, n):
    parts = []
    for _ in range(n):
        a = rng.randint(-39, 49)
        b = rng.randint(a + 1, 50)
        parts.append("%d %d\n" % (a, b))
    return "".join(parts)


def generate():
    rng = random.Random(408)
    cases = []
    cases.append(("样例", "0 39\n40 41\n"))
    cases.append(("全素数", "0 39\n"))
    cases.append(("出现合数", "40 50\n"))
    cases.append(("负区间", "-39 -1\n"))
    for _ in range(3):
        cases.append(("随机 20 组", block(rng, 20)))
    cases.append(("随机 100 组", block(rng, 100)))
    cases.append(("边界 -39 到 50", "-39 50\n"))
    cases.append(("跨越 40", "38 42\n"))
    return cases

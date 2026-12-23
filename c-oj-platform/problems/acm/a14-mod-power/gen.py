import random


def group(a, b):
    return "%d %d\n" % (a, b)


def block(rng, groups):
    parts = [group(rng.randint(0, 10000), rng.randint(0, 10000)) for _ in range(groups)]
    parts.append("0 0\n")
    return "".join(parts)


def generate():
    rng = random.Random(414)
    cases = []
    cases.append(("样例", "2 3\n3 4\n0 0\n"))
    cases.append(("0 与 1", "0 5\n1 10000\n5 0\n0 0\n"))
    cases.append(("普通幂", "2 10\n7 3\n12 4\n0 0\n"))
    for _ in range(3):
        cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("500 组", block(rng, 500)))
    cases.append(("500 组 × 大数", block(rng, 500)))
    cases.append(("大指数", "2 10000\n7 9999\n0 0\n"))
    cases.append(("边界值", "10000 10000\n9999 9999\n1000 1000\n0 0\n"))
    return cases

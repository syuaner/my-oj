import random


def block(rng, count):
    lines = []
    for _ in range(count):
        lines.append("%d %d" % (rng.randint(-10 ** 9, 10 ** 9),
                                rng.randint(-10 ** 9, 10 ** 9)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(401)
    cases = []
    cases.append(("样例", "1 2\n3 4\n5 6\n"))
    cases.append(("单组零", "0 0\n"))
    cases.append(("负数", "-5 3\n-7 -8\n100 -100\n"))
    cases.append(("边界值", "1000000000 1000000000\n-1000000000 -1000000000\n"
                           "1000000000 -1000000000\n"))
    for n in (5, 10, 20):
        cases.append(("随机多组", block(rng, n)))
    for n in (300, 500):
        cases.append(("较多组", block(rng, n)))
    cases.append(("1000 组", block(rng, 1000)))
    return cases

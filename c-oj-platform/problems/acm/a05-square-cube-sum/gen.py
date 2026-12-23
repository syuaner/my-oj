import random


def block(rng, n):
    return "".join("%d %d\n" % (rng.randint(0, 1000), rng.randint(0, 1000))
                   for _ in range(n))


def generate():
    rng = random.Random(405)
    cases = []
    cases.append(("样例", "1 3\n"))
    cases.append(("m > n", "10 2\n3 3\n"))
    cases.append(("包含 0", "0 4\n"))
    for _ in range(3):
        cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("随机 500 组", block(rng, 500)))
    cases.append(("随机 500 组（二）", block(rng, 500)))
    cases.append(("1000 组", block(rng, 1000)))
    cases.append(("全区间", "0 1000\n"))
    return cases

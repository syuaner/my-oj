import random


def line(rng):
    return "%.2f %d\n" % (rng.uniform(0.01, 10000.0), rng.randint(1, 100))


def block(rng, n):
    return "".join(line(rng) for _ in range(n))


def generate():
    rng = random.Random(407)
    cases = []
    cases.append(("样例", "2 2\n"))
    cases.append(("n = 1，m = 1", "1.00 1\n"))
    cases.append(("小 n 大 m", "0.01 100\n"))
    for _ in range(3):
        cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("随机 500 组", block(rng, 500)))
    cases.append(("随机 500 组（二）", block(rng, 500)))
    cases.append(("n = 10000", "10000.00 100\n"))
    cases.append(("1000 组", block(rng, 1000)))
    return cases

import random


def block(rng, n):
    return "".join("%d %d\n" % (rng.randint(1, 100), rng.randint(1, 100))
                   for _ in range(n))


def generate():
    rng = random.Random(409)
    cases = []
    cases.append(("样例", "3 2\n"))
    cases.append(("n = m = 1", "1 1\n"))
    cases.append(("一组", "5 5\n"))
    cases.append(("m > n", "3 100\n"))
    for _ in range(3):
        cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("随机 500 组", block(rng, 500)))
    cases.append(("n = m = 100", "100 100\n"))
    cases.append(("1000 组", block(rng, 1000)))
    return cases

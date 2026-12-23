import random


def line(rng):
    return "%.2f %.2f %.2f %.2f\n" % (rng.uniform(-1000, 1000), rng.uniform(-1000, 1000),
                                      rng.uniform(-1000, 1000), rng.uniform(-1000, 1000))


def block(rng, n):
    return "".join(line(rng) for _ in range(n))


def generate():
    rng = random.Random(403)
    cases = []
    cases.append(("样例", "0 0 3 4\n"))
    cases.append(("重合点与负坐标", "5 5 5 5\n-1 -2 -4 -6\n"))
    cases.append(("整数坐标", "0 0 6 8\n1 1 4 5\n"))
    cases.append(("随机 10 组", block(rng, 10)))
    cases.append(("随机 20 组", block(rng, 20)))
    cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("随机 200 组", block(rng, 200)))
    cases.append(("随机 200 组（二）", block(rng, 200)))
    cases.append(("500 组", block(rng, 500)))
    cases.append(("边界坐标", "1000 1000 -1000 -1000\n-1000 1000 1000 -1000\n"))
    return cases

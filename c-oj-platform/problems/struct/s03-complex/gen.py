import random


def line(a, b, c, d, op):
    return "%d %d %d %d %s\n" % (a, b, c, d, op)


def generate():
    rng = random.Random(103)
    cases = []
    cases.append(("样例 1（加法）", line(1, 2, 3, 4, "+")))
    cases.append(("样例 2（乘法）", line(1, 2, 3, 4, "*")))
    cases.append(("零与纯虚数", line(0, 1, 0, 2, "*")))
    cases.append(("结果虚部为 0", line(3, 2, 3, -2, "*")))
    cases.append(("减法得到负数", line(-5, 2, 3, 7, "-")))
    for _ in range(3):
        cases.append(("随机小整数", line(rng.randint(-10, 10), rng.randint(-10, 10),
                                        rng.randint(-10, 10), rng.randint(-10, 10),
                                        rng.choice("+-*"))))
    cases.append(("边界值", line(-1000, 1000, 1000, -1000, "*")))
    cases.append(("较大随机乘法", line(rng.randint(-1000, 1000), rng.randint(-1000, 1000),
                                      rng.randint(-1000, 1000), rng.randint(-1000, 1000), "*")))
    return cases

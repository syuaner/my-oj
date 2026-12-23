import random


def generate():
    rng = random.Random(201)
    cases = []
    cases.append(("样例", "3 5\n"))
    cases.append(("相等", "7 7\n"))
    cases.append(("一正一负", "-12 34\n"))
    for _ in range(5):
        cases.append(("随机整数", "%d %d\n" % (rng.randint(-1000, 1000), rng.randint(-1000, 1000))))
    cases.append(("正边界", "1000000000 -1000000000\n"))
    cases.append(("零", "0 0\n"))
    return cases

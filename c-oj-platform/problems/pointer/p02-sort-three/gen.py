import random


def generate():
    rng = random.Random(202)
    cases = []
    cases.append(("样例", "3 1 2\n"))
    cases.append(("三数相同", "4 4 4\n"))
    cases.append(("已经有序", "-5 0 9\n"))
    for _ in range(4):
        cases.append(("随机整数", "%d %d %d\n" % (rng.randint(-100, 100), rng.randint(-100, 100),
                                                rng.randint(-100, 100))))
    cases.append(("全负数", "-9 -2 -100\n"))
    cases.append(("边界值", "-1000000000 1000000000 0\n"))
    cases.append(("降序", "9 5 1\n"))
    return cases

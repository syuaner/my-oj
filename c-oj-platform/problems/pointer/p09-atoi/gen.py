import random


def generate():
    rng = random.Random(209)
    cases = []
    cases.append(("样例 1", "+42\n"))
    cases.append(("样例 2", "-0007\n"))
    cases.append(("零", "0\n"))
    cases.append(("负零", "-0\n"))
    cases.append(("前导零", "000123\n"))
    for _ in range(3):
        v = rng.randint(-10 ** 9, 10 ** 9)
        cases.append(("随机整数", "%d\n" % v))
    cases.append(("正边界", "+1000000000\n"))
    cases.append(("负边界", "-1000000000\n"))
    return cases

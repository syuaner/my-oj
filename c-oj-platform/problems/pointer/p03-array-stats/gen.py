import random


def generate():
    rng = random.Random(203)

    def block(n, lo, hi):
        vals = [rng.randint(lo, hi) for _ in range(n)]
        return "%d\n%s\n" % (n, " ".join(map(str, vals)))

    cases = []
    cases.append(("样例", "5\n1 2 3 4 5\n"))
    cases.append(("n=1", "1\n-7\n"))
    cases.append(("全负数", "5\n-1 -2 -3 -4 -5\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng.randint(2, 20), -1000, 1000)))
    for _ in range(2):
        cases.append(("中等规模随机", block(500, -1000000, 1000000)))
    cases.append(("n=1000 极值", block(1000, -1000000, 1000000)))
    cases.append(("n=1000 全正", block(1000, 0, 1000000)))
    return cases

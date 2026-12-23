import random


def generate():
    rng = random.Random(208)

    def block(n, lo=-10 ** 9, hi=10 ** 9):
        vals = [rng.randint(lo, hi) for _ in range(n)]
        return "%d\n%s\n" % (n, " ".join(map(str, vals)))

    cases = []
    cases.append(("样例", "6\n3 7 7 2 9 9\n"))
    cases.append(("n=1", "1\n-5\n"))
    cases.append(("全负数", "4\n-1 -9 -3 -2\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng.randint(2, 20))))
    cases.append(("n=10000", block(10000)))
    cases.append(("n=20000", block(20000)))
    vals = ["1000000000"] * 1000 + [str(rng.randint(-10 ** 9, 10 ** 8)) for _ in range(19000)]
    cases.append(("最大值集中在开头", "20000\n" + " ".join(vals) + "\n"))
    cases.append(("最大值在末尾", "20\n" + " ".join(str(i) for i in range(20)) + "\n"))
    return cases

import random


def generate():
    rng = random.Random(211)

    def block(n, lo=-10 ** 9, hi=10 ** 9):
        vals = [rng.randint(lo, hi) for _ in range(n)]
        return "%d\n%s\n" % (n, " ".join(map(str, vals)))

    cases = []
    cases.append(("样例", "5\n5 1 4 2 3\n"))
    cases.append(("n=1", "1\n0\n"))
    cases.append(("全部相同", "6\n7 7 7 7 7 7\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng.randint(2, 20))))
    cases.append(("n=10000", block(10000)))
    cases.append(("n=20000", block(20000)))
    vals = [str(rng.randint(0, 5)) for _ in range(20000)]
    cases.append(("大量重复值", "20000\n" + " ".join(vals) + "\n"))
    cases.append(("已排序逆序输入", "1000\n" + " ".join(str(i) for i in range(1000, 0, -1)) + "\n"))
    return cases

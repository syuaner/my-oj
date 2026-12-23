import random


def generate():
    rng = random.Random(217)

    def int_case(n, lo=-1000, hi=1000):
        vals = [rng.randint(lo, hi) for _ in range(n)]
        i, j = rng.randint(1, n), rng.randint(1, n)
        return "i %d\n%s\n%d %d\n" % (n, " ".join(map(str, vals)), i, j)

    def dbl_case(n):
        vals = ["%.2f" % (rng.randint(-10 ** 6, 10 ** 6) / 100.0) for _ in range(n)]
        i, j = rng.randint(1, n), rng.randint(1, n)
        return "d %d\n%s\n%d %d\n" % (n, " ".join(vals), i, j)

    cases = []
    cases.append(("样例（int）", "i 5\n10 20 30 40 50\n2 4\n"))
    cases.append(("double 数据", "d 4\n1.25 -3.50 0.00 8.75\n1 4\n"))
    cases.append(("负 int 与 i=j", "i 3\n-9 -8 -7\n2 2\n"))
    for _ in range(3):
        cases.append(("随机 int", int_case(rng.randint(2, 20))))
    for _ in range(2):
        cases.append(("随机 double", dbl_case(rng.randint(2, 20))))
    cases.append(("1000 个 int", int_case(1000, -10 ** 9, 10 ** 9)))
    cases.append(("1000 个 double", dbl_case(1000)))
    return cases

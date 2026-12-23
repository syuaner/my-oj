import random


def line(h, m, s, k):
    return "%d %d %d %d\n" % (h, m, s, k)


def generate():
    rng = random.Random(107)
    cases = []
    cases.append(("样例 1（跨天）", line(23, 59, 59, 2)))
    cases.append(("样例 2（k = 0）", line(0, 0, 0, 0)))
    cases.append(("恰好跨天", line(23, 59, 59, 1)))
    cases.append(("只进到分", line(10, 20, 30, 45)))
    for _ in range(3):
        cases.append(("随机时间", line(rng.randint(0, 23), rng.randint(0, 59),
                                      rng.randint(0, 59), rng.randint(0, 100000))))
    cases.append(("接近一天", line(0, 0, 0, 86399)))
    cases.append(("一天整", line(12, 0, 0, 86400)))
    cases.append(("k = 10^9", line(23, 59, 59, 10 ** 9)))
    return cases

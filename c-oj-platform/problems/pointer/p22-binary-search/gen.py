import random


def generate():
    rng = random.Random(222)
    cases = []
    cases.append(("样例", "5 3\n1 3 3 5 9\n3\n4\n9\n"))

    def random_case(n, q, distinct=False, lo=-100, hi=100):
        vals = sorted(rng.randint(lo, hi) for _ in range(n))
        if distinct:
            vals = sorted(rng.sample(range(lo, hi), n))
        lines = ["%d %d" % (n, q), " ".join(map(str, vals))]
        for _ in range(q):
            r = rng.random()
            if r < 0.5:
                x = rng.choice(vals)
            elif r < 0.75:
                x = vals[0]
            else:
                x = rng.randint(lo - 50, hi + 50)
            lines.append(str(x))
        return "\n".join(lines) + "\n"

    cases.append(("n=1 找不到", "1 2\n5\n3\n5\n"))
    cases.append(("全部相同", random_case(50, 10, lo=7, hi=7)))
    for _ in range(3):
        cases.append(("小规模随机", random_case(rng.randint(5, 30), 20)))
    cases.append(("n=q=10000 随机", random_case(10000, 10000, lo=-10000, hi=10000)))
    cases.append(("n=q=20000 无重复", random_case(20000, 20000, distinct=True, lo=-20000, hi=20000)))
    cases.append(("n=q=20000 大量重复", random_case(20000, 20000, lo=0, hi=10)))
    cases.append(("查询边界值", "5 5\n-1000000000 -1 0 1 1000000000\n"
                  "-1000000000\n1000000000\n0\n-2\n2\n"))
    return cases

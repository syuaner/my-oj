import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(302)
    cases = []
    cases.append(("样例", "5\n10 20 30 40 50\n"))
    cases.append(("n=1", "1\n-7\n"))
    cases.append(("全部相同", block([9] * 20)))
    for _ in range(3):
        cases.append(("小规模随机", block([rng.randint(-1000, 1000) for _ in range(rng.randint(5, 30))])))
    cases.append(("n=10000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)])))
    cases.append(("n=20000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)])))
    cases.append(("n=20000 递增", block(list(range(1, 20001)))))
    cases.append(("n=200 全负数", block([-i for i in range(200, 0, -1)])))
    return cases

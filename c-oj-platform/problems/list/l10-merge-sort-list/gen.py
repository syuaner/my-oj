import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(310)
    cases = []
    cases.append(("样例", "6\n3 1 4 1 5 9\n"))
    cases.append(("n=1", "1\n-5\n"))
    cases.append(("n=2 逆序", "2\n9 1\n"))
    for _ in range(3):
        cases.append(("小规模随机", block([rng.randint(-10 ** 9, 10 ** 9)
                                       for _ in range(rng.randint(3, 30))])))
    cases.append(("n=10000 随机", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)])))
    cases.append(("n=20000 随机", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)])))
    cases.append(("n=20000 完全逆序", block(list(range(20000, 0, -1)))))
    cases.append(("n=20000 全部相同", block([7] * 20000)))
    return cases

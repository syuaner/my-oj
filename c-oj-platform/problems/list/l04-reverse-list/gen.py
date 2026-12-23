import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(304)
    cases = []
    cases.append(("样例", "5\n1 2 3 4 5\n"))
    cases.append(("n=1", "1\n0\n"))
    cases.append(("n=2", "2\n-3 8\n"))
    for _ in range(3):
        cases.append(("小规模随机", block([rng.randint(-1000, 1000) for _ in range(rng.randint(3, 30))])))
    cases.append(("n=10000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)])))
    cases.append(("n=20000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)])))
    cases.append(("n=20000 递增", block(list(range(1, 20001)))))
    cases.append(("n=20000 递减", block(list(range(20000, 0, -1)))))
    return cases

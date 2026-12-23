import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(307)
    cases = []
    cases.append(("样例", "5\n1 2 3 4 5\n"))
    cases.append(("n=1", "1\n99\n"))
    cases.append(("n=4 偶数", "4\n10 20 30 40\n"))
    for _ in range(3):
        cases.append(("小规模随机", block([rng.randint(-1000, 1000) for _ in range(rng.randint(2, 30))])))
    cases.append(("n=10000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)])))
    cases.append(("n=20000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)])))
    cases.append(("n=19999", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(19999)])))
    cases.append(("全部相同", block([8] * 20000)))
    return cases

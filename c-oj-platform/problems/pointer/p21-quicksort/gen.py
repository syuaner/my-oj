import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(221)
    cases = []
    cases.append(("样例", "6\n3 1 4 1 5 9\n"))
    cases.append(("n=1", "1\n-5\n"))
    cases.append(("全部相同", block([7] * 50)))
    for _ in range(3):
        cases.append(("小规模随机", block([rng.randint(-10 ** 9, 10 ** 9)
                                       for _ in range(rng.randint(5, 30))])))
    cases.append(("n=10000 随机", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)])))
    cases.append(("n=20000 随机", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)])))
    cases.append(("n=20000 已升序", block(list(range(20000)))))
    cases.append(("n=20000 已降序", block(list(range(20000, 0, -1)))))
    return cases

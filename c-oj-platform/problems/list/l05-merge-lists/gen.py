import random


def block(a, b):
    return "%d %d\n%s\n%s\n" % (len(a), len(b), " ".join(map(str, a)), " ".join(map(str, b)))


def generate():
    rng = random.Random(305)
    cases = []
    cases.append(("样例", "3 3\n1 3 5\n2 4 6\n"))
    cases.append(("n=m=1", "1 1\n5\n2\n"))
    cases.append(("全部相同", block([7] * 8, [7] * 8)))
    cases.append(("交错", block([1, 4, 7, 10], [2, 3, 8, 11])))
    for _ in range(3):
        a = sorted(rng.randint(-100, 100) for _ in range(rng.randint(3, 20)))
        b = sorted(rng.randint(-100, 100) for _ in range(rng.randint(3, 20)))
        cases.append(("随机小数据", block(a, b)))
    cases.append(("5000 + 5000", block(sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(5000)),
                                       sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(5000)))))
    cases.append(("10000 + 10000", block(sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)),
                                          sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)))))
    cases.append(("交替大小", block(list(range(0, 10000, 2)), list(range(1, 10000, 2)))))
    return cases

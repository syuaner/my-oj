import random


def block(a, b):
    return "%d %d\n%s\n%s\n" % (len(a), len(b), " ".join(map(str, a)), " ".join(map(str, b)))


def generate():
    rng = random.Random(225)
    cases = []
    cases.append(("样例", "3 3\n1 3 5\n2 4 6\n"))
    cases.append(("n=1 m=1", "1 1\n5\n2\n"))
    cases.append(("全部相同", block([7] * 10, [7] * 10)))
    cases.append(("一个数组全小于另一个", block([1, 2, 3], [100, 200, 300])))
    for _ in range(3):
        cases.append(("随机小数据", block(sorted(rng.randint(-100, 100) for _ in range(rng.randint(5, 30))),
                                        sorted(rng.randint(-100, 100) for _ in range(rng.randint(5, 30))))))
    cases.append(("10000 + 10000", block(sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)),
                                         sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)))))
    cases.append(("20000 + 20000", block(sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)),
                                         sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)))))
    cases.append(("交替大小", block(list(range(0, 20000, 2)), list(range(1, 20000, 2)))))
    return cases

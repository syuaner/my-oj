import random


def generate():
    rng = random.Random(308)
    cases = []
    cases.append(("样例", "5 2\n"))
    cases.append(("n=1", "1 1\n"))
    cases.append(("k=1", "6 1\n"))
    cases.append(("k 大于 n", "5 12\n"))
    for _ in range(3):
        cases.append(("小规模随机", "%d %d\n" % (rng.randint(2, 20), rng.randint(1, 20))))
    cases.append(("n=2000", "%d %d\n" % (2000, rng.randint(1, 2000))))
    cases.append(("n=5000", "%d %d\n" % (5000, rng.randint(1, 5000))))
    cases.append(("n=5000 k=2", "5000 2\n"))
    return cases

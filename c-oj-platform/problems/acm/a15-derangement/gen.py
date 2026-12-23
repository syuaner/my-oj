import random


def generate():
    rng = random.Random(415)
    cases = []
    cases.append(("样例", "2\n3\n"))
    cases.append(("n = 1", "1\n"))
    cases.append(("n = 4", "4\n"))
    cases.append(("小 n", "5\n6\n7\n8\n"))
    for _ in range(3):
        cases.append(("随机 10 组", "".join("%d\n" % rng.randint(1, 20) for _ in range(10))))
    cases.append(("随机 50 组", "".join("%d\n" % rng.randint(1, 20) for _ in range(50))))
    cases.append(("n = 20", "20\n"))
    cases.append(("多组边界", "19\n20\n18\n17\n"))
    return cases

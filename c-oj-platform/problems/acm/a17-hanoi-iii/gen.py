import random


def generate():
    rng = random.Random(417)
    cases = []
    cases.append(("样例", "1\n2\n3\n"))
    cases.append(("n = 4", "4\n"))
    cases.append(("小 n", "5\n6\n7\n8\n"))
    for _ in range(3):
        cases.append(("随机 10 组", "".join("%d\n" % rng.randint(1, 35) for _ in range(10))))
    cases.append(("随机 50 组", "".join("%d\n" % rng.randint(1, 35) for _ in range(50))))
    cases.append(("n = 20", "20\n"))
    cases.append(("n = 35", "35\n"))
    cases.append(("多组边界", "33\n34\n35\n1\n"))
    return cases

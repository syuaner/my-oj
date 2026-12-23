import random


def block(rng, groups):
    return "".join("%d\n" % rng.randint(1, 30) for _ in range(groups))


def generate():
    rng = random.Random(413)
    cases = []
    cases.append(("样例", "3\n"))
    cases.append(("n = 1", "1\n"))
    cases.append(("n = 2", "2\n"))
    cases.append(("n = 5", "5\n"))
    for _ in range(3):
        cases.append(("随机 10 组", block(rng, 10)))
    cases.append(("随机 20 组", block(rng, 20)))
    cases.append(("n = 30", "30\n"))
    cases.append(("多组大 n", "30\n29\n28\n"))
    return cases

import random


def case(vals):
    return "%d %s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(416)
    cases = []
    cases.append(("样例", "2\n5 6 -1 5 4 -7\n7 0 6 -1 1 -6 7 -5\n"))
    cases.append(("n = 1", "1\n1 -5\n"))
    cases.append(("全负数", "1\n10 -5 -2 -8 -1 -9 -3 -7 -4 -6 -10\n"))
    cases.append(("全 0", "1\n20 " + " ".join(["0"] * 20) + "\n"))
    cases.append(("全正数", "1\n10 " + " ".join(map(str, range(1, 11))) + "\n"))
    for _ in range(3):
        parts = ["5\n"]
        for _ in range(5):
            parts.append(case([rng.randint(-20, 20) for _ in range(20)]))
        cases.append(("随机 5 组", "".join(parts)))
    parts = ["10\n"]
    for _ in range(10):
        parts.append(case([rng.randint(-1000, 1000) for _ in range(1000)]))
    cases.append(("10 组 × n = 1000", "".join(parts)))
    parts = ["2\n"]
    parts.append(case([rng.randint(-1000, 1000) for _ in range(100000)]))
    parts.append(case([rng.randint(-1000, 1000) for _ in range(100000)]))
    cases.append(("2 组 × n = 100000", "".join(parts)))
    return cases

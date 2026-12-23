import random


def case(rng, n, lo, hi):
    vals = [rng.randint(lo, hi) for _ in range(n)]
    return "%d\n%s\n" % (n, " ".join(map(str, vals)))


def generate():
    rng = random.Random(422)
    cases = []
    cases.append(("样例", "1\n6\n3 1 3 2 1 3\n"))
    cases.append(("n = 1", "1\n1\n-7\n"))
    cases.append(("全部相同", "1\n10\n" + " ".join(["5"] * 10) + "\n"))
    cases.append(("全部不同", "1\n8\n8 7 6 5 4 3 2 1\n"))
    cases.append(("含负数", "1\n10\n-1 -1 0 2 2 2 -5 -5 7 0\n"))
    parts = ["5\n"]
    for _ in range(5):
        parts.append(case(rng, 20, 0, 5))
    cases.append(("T = 5、n = 20", "".join(parts)))
    parts = ["3\n"]
    for _ in range(3):
        parts.append(case(rng, 1000, -1000, 1000))
    cases.append(("3 组 × n = 1000", "".join(parts)))
    cases.append(("n = 100000", "1\n" + case(rng, 100000, 1, 100000)))
    cases.append(("n = 60000（跨度大）", "1\n" + case(rng, 60000, -1000000000, 1000000000)))
    cases.append(("并列次数", "1\n12\n1 2 3 1 2 3 4 5 4 5 6 7\n"))
    return cases

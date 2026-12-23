import random


def group(rng, n, mode="mixed"):
    if mode == "zero":
        vals = [0] * n
    else:
        vals = []
        for _ in range(n):
            r = rng.random()
            if mode == "no_negative" and r < 0.4:
                vals.append(0)
            elif r < 0.4:
                vals.append(-rng.randint(1, 1000))
            elif r < 0.6:
                vals.append(0)
            else:
                vals.append(rng.randint(1, 1000))
    return "%d\n%s\n" % (n, " ".join(map(str, vals)))


def block(rng, groups):
    parts = [group(rng, rng.randint(1, 100)) for _ in range(groups)]
    parts.append("0\n")
    return "".join(parts)


def generate():
    rng = random.Random(406)
    cases = []
    cases.append(("样例", "5\n-1 0 1 2 3\n0\n"))
    cases.append(("n = 1 多组", "1\n-5\n1\n7\n1\n0\n0\n"))
    cases.append(("全为 0", group(rng, 3, "zero") + group(rng, 5, "zero") + "0\n"))
    cases.append(("没有负数", group(rng, 8, "no_negative") + "0\n"))
    for _ in range(3):
        cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("随机 500 组", block(rng, 500)))
    cases.append(("100 组 × n=100", block(rng, 100)))
    cases.append(("边界值", "4\n-1000 0 1000 1\n0\n"))
    return cases

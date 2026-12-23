import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(306)
    cases = []
    cases.append(("样例", "7\n1 1 2 3 3 3 4\n"))
    cases.append(("n=1", "1\n5\n"))
    cases.append(("全部相同", block([2] * 30)))
    cases.append(("无重复", block([1, 2, 3, 4, 5])))
    for _ in range(3):
        cases.append(("少量重复", block(sorted(rng.randint(0, 10) for _ in range(rng.randint(5, 30))))))
    cases.append(("10000 个大量重复", block(sorted(rng.randint(0, 50) for _ in range(10000)))))
    cases.append(("20000 个大量重复", block(sorted(rng.randint(0, 100) for _ in range(20000)))))
    cases.append(("20000 个全相同", block([42] * 20000)))
    return cases

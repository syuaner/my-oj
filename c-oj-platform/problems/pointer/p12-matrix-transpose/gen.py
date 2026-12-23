import random


def build(n, m):
    lines = ["%d %d" % (n, m)]
    for _ in range(n):
        lines.append(" ".join(str(rng.randint(-1000, 1000)) for _ in range(m)))
    return "\n".join(lines) + "\n"


rng = random.Random(212)


def generate():
    cases = []
    cases.append(("样例", "2 3\n1 2 3\n4 5 6\n"))
    cases.append(("1x1", build(1, 1)))
    cases.append(("1x5", build(1, 5)))
    cases.append(("5x1", build(5, 1)))
    for _ in range(3):
        cases.append(("随机 20x30", build(20, 30)))
    cases.append(("随机 120x80", build(120, 80)))
    cases.append(("随机 150x150", build(150, 150)))
    cases.append(("200x200", build(200, 200)))
    return cases

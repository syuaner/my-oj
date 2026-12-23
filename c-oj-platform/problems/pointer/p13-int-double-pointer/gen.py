import random

rng = random.Random(213)


def build(n, m):
    lines = ["%d %d" % (n, m)]
    for _ in range(n):
        lines.append(" ".join(str(rng.randint(-1000, 1000)) for _ in range(m)))
    return "\n".join(lines) + "\n"


def generate():
    cases = []
    cases.append(("样例", "2 3\n1 2 3\n4 5 6\n"))
    cases.append(("1x1", build(1, 1)))
    cases.append(("单行多列", build(1, 50)))
    cases.append(("单列多行", build(50, 1)))
    for _ in range(3):
        cases.append(("随机 20x20", build(20, 20)))
    cases.append(("随机 120x80", build(120, 80)))
    cases.append(("随机 150x150", build(150, 150)))
    cases.append(("200x200", build(200, 200)))
    return cases

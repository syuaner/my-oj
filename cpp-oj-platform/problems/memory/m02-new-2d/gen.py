import random


def build(rng, r, c):
    lines = [f"{r} {c}"]
    for _ in range(r):
        lines.append(" ".join(str(rng.randint(-1000, 1000)) for _ in range(c)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(3002)
    cases = []
    cases.append(("样例", "2 3\n1 2 3\n4 5 6\n"))
    cases.append(("1x1", build(rng, 1, 1)))
    cases.append(("单行与单列", build(rng, 1, 40)))
    cases.append(("单列多行", build(rng, 40, 1)))
    for _ in range(2):
        cases.append(("随机 20x30", build(rng, 20, 30)))
    cases.append(("随机 80x60", build(rng, 80, 60)))
    cases.append(("随机 120x100", build(rng, 120, 100)))
    cases.append(("随机 120x120", build(rng, 120, 120)))
    cases.append(("最大 200x200", build(rng, 200, 200)))
    return cases

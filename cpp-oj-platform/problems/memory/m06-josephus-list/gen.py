import random


def build(pairs):
    lines = [str(len(pairs))] + [f"{n} {k}" for n, k in pairs]
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(3006)
    cases = []
    cases.append(("样例", "3\n5 2\n7 3\n1 5\n"))
    cases.append(("边界 n=1 与 k=1", build([(1, 1), (1, 100), (5, 1), (10, 1), (2, 2), (2, 3)])))
    cases.append(("k 大于 n", build([(3, 10), (4, 100), (7, 999), (12, 500)])))
    for i in range(3):
        pairs = [(rng.randint(10, 200), rng.randint(1, 200)) for _ in range(8)]
        cases.append((f"中等随机 #{i+1}", build(pairs)))
    for i in range(3):
        pairs = [(rng.randint(300, 1000), rng.randint(1, 1000)) for _ in range(8)]
        cases.append((f"较大规模 #{i+1}", build(pairs)))
    pairs = [(2000, rng.randint(500, 1000)) for _ in range(10)]
    cases.append(("最大规模", build(pairs)))
    return cases

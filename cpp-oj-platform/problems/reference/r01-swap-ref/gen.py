import random


def make_case(rng, n, q):
    arr = [rng.randint(-10**9, 10**9) for _ in range(n)]
    lines = [f"{n} {q}", " ".join(map(str, arr))]
    for _ in range(q):
        i = rng.randrange(n)
        j = rng.randrange(n)
        lines.append(f"{i} {j}")
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(2001)
    cases = []
    cases.append(("样例", "5 3\n10 20 30 40 50\n0 4\n1 3\n2 2\n"))
    cases.append(("单元素自交换", "1 3\n-999999999\n0 0\n0 0\n0 0\n"))
    cases.append(("密集自交换与极值", "4 6\n-1000000000 0 1000000000 42\n0 0\n1 1\n0 2\n2 2\n3 0\n1 3\n"))
    for i, (n, q) in enumerate([(20, 100), (80, 400), (200, 1000)], 1):
        cases.append((f"中等随机 #{i}", make_case(rng, n, q)))
    for i, (n, q) in enumerate([(1000, 5000), (2000, 12000), (3000, 20000)], 1):
        cases.append((f"较大随机 #{i}", make_case(rng, n, q)))
    cases.append(("最大规模", make_case(rng, 10000, 50000)))
    return cases

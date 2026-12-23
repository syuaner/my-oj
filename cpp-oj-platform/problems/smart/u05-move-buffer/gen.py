import random


def build_case(a, b, idx, delta):
    lines = [f"{len(a)} {len(b)} {idx} {delta}"]
    if a:
        lines.append(" ".join(map(str, a)))
    if b:
        lines.append(" ".join(map(str, b)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(7505)
    cases = []

    # 1: 样例
    cases.append(("样例", "4 3 1 10\n1 2 3 4\n10 20 30\n"))

    # 2: 全空缓冲区
    cases.append(("全空缓冲区", build_case([], [], 0, 5)))

    # 3: 一空一非空
    cases.append(("一空一非空", build_case([7, -3, 12], [], 2, -20)))

    # 4-6: 中等随机
    for n, m in [(20, 35), (150, 80), (500, 500)]:
        a = [rng.randint(-1000, 1000) for _ in range(n)]
        b = [rng.randint(-1000, 1000) for _ in range(m)]
        idx = rng.randrange(n)
        delta = rng.randint(-1000, 1000)
        cases.append((f"中等随机 n={n} m={m}", build_case(a, b, idx, delta)))

    # 7-9: 较大规模
    for n, m in [(3000, 2000), (6000, 8000), (10000, 10000)]:
        a = [rng.randint(-100000, 100000) for _ in range(n)]
        b = [rng.randint(-100000, 100000) for _ in range(m)]
        idx = rng.randrange(n)
        delta = rng.randint(-100000, 100000)
        cases.append((f"较大规模 n={n} m={m}", build_case(a, b, idx, delta)))

    # 10: 最大规模
    n, m = 50000, 50000
    a = [rng.randint(-100000, 100000) for _ in range(n)]
    b = [rng.randint(-100000, 100000) for _ in range(m)]
    idx = rng.randrange(n)
    delta = rng.randint(-100000, 100000)
    cases.append(("最大规模", build_case(a, b, idx, delta)))

    return cases

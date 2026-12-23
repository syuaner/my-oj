import random


def make_case(arr):
    return f"{len(arr)}\n" + " ".join(map(str, arr)) + "\n"


def generate():
    rng = random.Random(6601)
    cases = []
    cases.append(("样例", "3\n1 2 9\n"))
    cases.append(("单堆零代价", make_case([1000000])))
    cases.append(("两堆与全等堆", make_case([5, 5, 5, 5, 5, 5, 5, 5])))

    for idx in range(3):
        n = rng.randint(50, 500)
        cases.append((f"中等随机 #{idx + 1}", make_case([rng.randint(1, 10000) for _ in range(n)])))

    for idx, n in enumerate([5000, 15000, 30000], 1):
        cases.append((f"大数防溢出 n={n}", make_case([rng.randint(500000, 1000000) for _ in range(n)])))

    cases.append(("最大规模 n=100000", make_case([rng.randint(1, 1000000) for _ in range(100000)])))
    return cases

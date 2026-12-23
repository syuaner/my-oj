import random


def build(arr):
    return f"{len(arr)}\n" + " ".join(map(str, arr)) + "\n"


def generate():
    rng = random.Random(3001)
    cases = []
    cases.append(("样例", "5\n3 -1 4 1 5\n"))
    cases.append(("单元素", build([42])))
    cases.append(("逆序与重复", build([10, 10, 5, 0, -3, -3, -100])))
    for _ in range(3):
        n = rng.randint(50, 1000)
        cases.append((f"随机 n={n}", build([rng.randint(-100000, 100000) for _ in range(n)])))
    cases.append(("极值边界", build([1000000000, -1000000000, 0, -1, 1] * 200)))
    cases.append(("较大随机", build([rng.randint(-1000000000, 1000000000) for _ in range(20000)])))
    cases.append(("倒序较大", build(list(range(50000, 0, -1)))))
    cases.append(("最大规模", build([rng.randint(-1000000000, 1000000000) for _ in range(100000)])))
    return cases

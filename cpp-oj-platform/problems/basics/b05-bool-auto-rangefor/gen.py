import random


def build(arr):
    return f"{len(arr)}\n" + " ".join(map(str, arr)) + "\n"


def generate():
    rng = random.Random(1005)
    cases = []
    cases.append(("样例", "6\n-3 1 2 4 17 15\n"))
    cases.append(("无素数", build([-1000000, -7, 0, 1, 4, 9, 15, 21, 999999])))
    cases.append(("极小与重复素数", build([2, 2, 3, 1, 0, -2, 999983])))
    for i, n in enumerate([30, 300, 1000], 1):
        arr = [rng.randint(-5000, 50000) for _ in range(n)]
        cases.append((f"中等随机 #{i}", build(arr)))
    for i, n in enumerate([5000, 12000, 20000], 1):
        arr = [rng.randint(-100000, 1000000) for _ in range(n)]
        cases.append((f"大数值 #{i}", build(arr)))
    cases.append(("最大规模", build([rng.randint(-1000000, 1000000) for _ in range(50000)])))
    return cases

import random


def build(arr):
    return f"{len(arr)}\n" + " ".join(map(str, arr)) + "\n"


def generate():
    rng = random.Random(1001)
    cases = []
    cases.append(("样例", "4\n10 20 30 35\n"))
    cases.append(("单元素", build([-7])))
    cases.append(("正负混合", build([-5, -4, 0, 2, 3])))
    for _ in range(3):
        n = rng.randint(50, 1000)
        cases.append((f"随机 n={n}", build([rng.randint(-10000, 10000) for _ in range(n)])))
    for _ in range(3):
        n = 5000
        cases.append(("大数防溢出", build([rng.randint(500000, 1000000) for _ in range(n)])))
    cases.append(("最大规模", build([rng.randint(-1000000, 1000000) for _ in range(100000)])))
    return cases

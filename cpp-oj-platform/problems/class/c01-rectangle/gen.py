import random


def build(rows):
    return f"{len(rows)}\n" + "\n".join(f"{w:.4f} {h:.4f} {f:.4f}" for w, h, f in rows) + "\n"


def generate():
    rng = random.Random(4001)
    cases = []
    cases.append(("样例", "2\n3 4 2\n1.5 2.5 0.5\n"))
    cases.append(("极小正数", build([(0.001, 0.002, 1.0), (1.0, 1.0, 0.01), (0.5, 0.25, 4.0)])))
    cases.append(("缩放为 1 与大缩放", build([(10.0, 20.0, 1.0), (12.34, 56.78, 100.0), (1000.0, 2000.0, 0.001)])))
    for i in range(3):
        t = rng.randint(20, 100)
        rows = [(rng.uniform(0.1, 100.0), rng.uniform(0.1, 100.0), rng.uniform(0.1, 10.0)) for _ in range(t)]
        cases.append((f"中等随机 #{i+1}", build(rows)))
    for i in range(3):
        t = rng.randint(200, 500)
        rows = [(rng.uniform(1.0, 5000.0), rng.uniform(1.0, 5000.0), rng.uniform(0.01, 50.0)) for _ in range(t)]
        cases.append((f"较大随机 #{i+1}", build(rows)))
    rows = [(rng.uniform(0.01, 10000.0), rng.uniform(0.01, 10000.0), rng.uniform(0.01, 100.0)) for _ in range(1000)]
    cases.append(("最大规模", build(rows)))
    return cases

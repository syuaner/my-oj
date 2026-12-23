import random


def make_case(rng, q):
    lines = [str(q)]
    for _ in range(q):
        cmd = rng.choice(["C", "S", "L"])
        if cmd == "C":
            r = rng.uniform(0.0, 5000.0)
            lines.append(f"C {r:.4f}")
        elif cmd == "S":
            a = rng.uniform(0.0, 5000.0)
            lines.append(f"S {a:.4f}")
        else:
            lo = rng.uniform(-50000.0, 50000.0)
            hi = lo + rng.uniform(0.0, 50000.0)
            x = rng.uniform(-100000.0, 100000.0)
            lines.append(f"L {x:.4f} {lo:.4f} {hi:.4f}")
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(1006)
    cases = []
    cases.append(("样例", "4\nC 2\nS 3.5\nL 15 0 10\nL -3 0 10\n"))
    cases.append(("零与端点", "6\nC 0\nS 0\nL 5 5 5\nL 0 0 10\nL 10 0 10\nL 4.5 0 10\n"))
    cases.append(("大值与负区间", "5\nC 10000\nS 10000\nL -100 -50 -10\nL -30 -50 -10\nL 0 -50 -10\n"))
    for i, q in enumerate([50, 150, 300], 1):
        cases.append((f"中等随机 #{i}", make_case(rng, q)))
    for i, q in enumerate([800, 1400, 2000], 1):
        cases.append((f"较大随机 #{i}", make_case(rng, q)))
    cases.append(("最大规模", make_case(rng, 5000)))
    return cases

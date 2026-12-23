import random


def rand_tri(rng, lo, hi):
    a = round(rng.uniform(lo, hi), 2)
    b = round(rng.uniform(lo, hi), 2)
    c_lo = abs(a - b) + 0.5
    c_hi = min(a + b - 0.5, hi)
    if c_lo >= c_hi:
        a = b = round(rng.uniform(lo, hi), 2)
        c = a
    else:
        c = round(rng.uniform(c_lo, c_hi), 2)
    return f"T {a} {b} {c}"


def make_case(items):
    return f"{len(items)}\n" + "\n".join(items) + "\n"


def generate():
    rng = random.Random(5101)
    cases = []
    cases.append(("样例", "3\nC 2\nR 3 4\nT 3 4 5\n"))
    cases.append(("全圆", make_case(["C 1", "C 0.5", "C 10", "C 2.5"])))
    cases.append(("全矩形", make_case(["R 1 1", "R 2.5 4.2", "R 100 0.25"])))
    cases.append(("全三角形", make_case(["T 3 4 5", "T 5 5 5", "T 7 8 9", "T 1.5 2.0 2.5"])))

    for idx in range(3):
        n = rng.randint(15, 50)
        items = []
        for _ in range(n):
            k = rng.choice("CRT")
            if k == "C":
                items.append(f"C {round(rng.uniform(0.5, 50.0), 2)}")
            elif k == "R":
                items.append(f"R {round(rng.uniform(0.5, 50.0), 2)} {round(rng.uniform(0.5, 50.0), 2)}")
            else:
                items.append(rand_tri(rng, 2.0, 50.0))
        cases.append((f"中等随机 #{idx + 1}", make_case(items)))

    for idx in range(2):
        n = 200 + idx * 100
        items = []
        for _ in range(n):
            k = rng.choice("CRT")
            if k == "C":
                items.append(f"C {round(rng.uniform(1.0, 500.0), 3)}")
            elif k == "R":
                items.append(f"R {round(rng.uniform(1.0, 500.0), 3)} {round(rng.uniform(1.0, 500.0), 3)}")
            else:
                items.append(rand_tri(rng, 5.0, 500.0))
        cases.append((f"较大规模 n={n}", make_case(items)))

    items = []
    for _ in range(1000):
        k = rng.choice("CRT")
        if k == "C":
            items.append(f"C {round(rng.uniform(1.0, 1000.0), 2)}")
        elif k == "R":
            items.append(f"R {round(rng.uniform(1.0, 1000.0), 2)} {round(rng.uniform(1.0, 1000.0), 2)}")
        else:
            items.append(rand_tri(rng, 10.0, 1000.0))
    cases.append(("最大规模 n=1000", make_case(items)))
    return cases

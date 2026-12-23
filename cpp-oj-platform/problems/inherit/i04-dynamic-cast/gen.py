import random


def make_case(d, items):
    return f"{len(items)} {d}\n" + ("\n".join(items) + "\n" if items else "")


def generate():
    rng = random.Random(5401)
    cases = []
    cases.append(("样例", "3 1.0\nC 2\nR 3 4\nC 1\n"))
    cases.append(("全矩形无圆", make_case(5.0, ["R 2 3", "R 4.5 2", "R 10 10"])))
    cases.append(("全圆", make_case(0.5, ["C 1", "C 2.5", "C 3", "C 0.5"])))
    cases.append(("含 nullptr 与空增长", make_case(2.0, ["N", "C 3", "N", "R 2 5", "C 1.5", "N"])))

    for idx in range(3):
        n = rng.randint(20, 100)
        d = round(rng.uniform(0.0, 15.0), 2)
        items = []
        for _ in range(n):
            k = rng.choices(["C", "R", "N"], weights=[45, 45, 10])[0]
            if k == "C":
                items.append(f"C {round(rng.uniform(0.5, 50.0), 2)}")
            elif k == "R":
                items.append(f"R {round(rng.uniform(0.5, 50.0), 2)} {round(rng.uniform(0.5, 50.0), 2)}")
            else:
                items.append("N")
        cases.append((f"中等随机 #{idx + 1}", make_case(d, items)))

    for idx, n in enumerate([400, 800], 1):
        d = round(rng.uniform(1.0, 50.0), 2)
        items = []
        for _ in range(n):
            k = rng.choices(["C", "R", "N"], weights=[50, 45, 5])[0]
            if k == "C":
                items.append(f"C {round(rng.uniform(1.0, 200.0), 2)}")
            elif k == "R":
                items.append(f"R {round(rng.uniform(1.0, 200.0), 2)} {round(rng.uniform(1.0, 200.0), 2)}")
            else:
                items.append("N")
        cases.append((f"较大规模 n={n}", make_case(d, items)))

    items = []
    for _ in range(2000):
        k = rng.choices(["C", "R", "N"], weights=[48, 48, 4])[0]
        if k == "C":
            items.append(f"C {round(rng.uniform(1.0, 500.0), 2)}")
        elif k == "R":
            items.append(f"R {round(rng.uniform(1.0, 500.0), 2)} {round(rng.uniform(1.0, 500.0), 2)}")
        else:
            items.append("N")
    cases.append(("最大规模 n=2000", make_case(3.25, items)))
    return cases

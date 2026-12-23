import random


def make_case(lines):
    return f"{len(lines)}\n" + "\n".join(lines) + "\n"


def rand_name(rng, idx, long_prob=0.4):
    if rng.random() < long_prob:
        return f"Employee_LongName_Department_{idx:04d}_{rng.randint(10000, 99999)}"
    return f"Emp{idx:03d}"


def generate():
    rng = random.Random(5201)
    cases = []
    cases.append((
        "样例",
        "4\nM Alice 12000 3000\nE Bob 150 100\nI Carol 4500\nE Dave 200 80\n",
    ))
    cases.append(("单人", make_case(["I SoloIntern_With_Very_Long_Name_To_Force_Heap 3200.5"])))
    cases.append((
        "全员同薪按姓名排序",
        make_case([
            "M Zeta_Long_Employee_Name_001 6000 4000",
            "E Alpha_Long_Employee_Name_002 100 100",
            "I Beta_Long_Employee_Name_003 10000",
            "M Gamma_Long_Employee_Name_004 10000 0",
        ]),
    ))

    for t in range(3):
        n = rng.randint(15, 40)
        lines = []
        for i in range(n):
            k = rng.choice("MEI")
            nm = rand_name(rng, i, 0.5)
            if k == "M":
                lines.append(f"M {nm} {rng.randint(8000, 25000)} {rng.randint(0, 8000)}")
            elif k == "E":
                lines.append(f"E {nm} {round(rng.uniform(50, 300), 2)} {rng.randint(40, 200)}")
            else:
                lines.append(f"I {nm} {round(rng.uniform(2000, 8000), 2)}")
        cases.append((f"中等随机 #{t + 1}", make_case(lines)))

    for t in range(3):
        n = 150 + t * 75
        lines = []
        for i in range(n):
            k = rng.choice("MEI")
            nm = rand_name(rng, i, 0.6)
            if k == "M":
                lines.append(f"M {nm} {round(rng.uniform(10000, 50000), 2)} {round(rng.uniform(0, 15000), 2)}")
            elif k == "E":
                lines.append(f"E {nm} {round(rng.uniform(80, 400), 2)} {round(rng.uniform(20, 220), 1)}")
            else:
                lines.append(f"I {nm} {round(rng.uniform(1500, 10000), 2)}")
        cases.append((f"较大规模 n={n}", make_case(lines)))

    lines = []
    for i in range(1000):
        k = rng.choice("MEI")
        nm = rand_name(rng, i, 0.5)
        if k == "M":
            lines.append(f"M {nm} {rng.randint(10000, 80000)} {rng.randint(0, 20000)}")
        elif k == "E":
            lines.append(f"E {nm} {rng.randint(50, 500)} {rng.randint(10, 250)}")
        else:
            lines.append(f"I {nm} {rng.randint(1000, 12000)}")
    cases.append(("最大规模 n=1000", make_case(lines)))
    return cases

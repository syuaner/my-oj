import random


def make_case(k, rows):
    return f"{len(rows)} {k}\n" + "\n".join(rows) + "\n"


def generate():
    rng = random.Random(6201)
    cases = []
    cases.append((
        "样例",
        "4 3\nAlice 90 95 85\nBob 95 90 85\nCarol 90 95 85\nDave 80 100 100\n",
    ))
    cases.append(("单人", make_case(1, ["OnlyOne 88 99 77"])))
    cases.append((
        "全员同总分同数学按姓名",
        make_case(4, [
            "Zoe 80 90 80",
            "Amy 70 90 90",
            "Ben 90 90 70",
            "Carl 85 90 75",
            "Dan 80 85 85",
        ]),
    ))

    for idx in range(3):
        n = rng.randint(50, 500)
        k = rng.randint(1, n)
        rows = [
            f"Stu{i:04d} {rng.randint(60, 100)} {rng.randint(60, 100)} {rng.randint(60, 100)}"
            for i in range(n)
        ]
        rng.shuffle(rows)
        cases.append((f"中等随机 #{idx + 1}", make_case(k, rows)))

    for idx, n in enumerate([3000, 10000, 30000], 1):
        k = min(n, 200)
        rows = [
            f"S{rng.randint(10, 99)}_{i:05d} {rng.randint(0, 100)} {rng.randint(0, 100)} {rng.randint(0, 100)}"
            for i in range(n)
        ]
        cases.append((f"较大规模 n={n}", make_case(k, rows)))

    n = 100000
    k = 1000
    rows = [
        f"U{rng.randint(100, 999)}_{i:06d} {rng.randint(0, 100)} {rng.randint(0, 100)} {rng.randint(0, 100)}"
        for i in range(n)
    ]
    cases.append(("最大规模 n=100000", make_case(k, rows)))
    return cases

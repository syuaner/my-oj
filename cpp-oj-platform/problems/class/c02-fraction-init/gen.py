import random


def build(ops):
    return f"{len(ops)}\n" + "\n".join(ops) + "\n"


def gen_random(rng, q, bound):
    ops = []
    for _ in range(q):
        r = rng.random()
        if r < 0.1:
            ops.append("DEF")
        elif r < 0.3:
            ops.append(f"ONE {rng.randint(-bound, bound)}")
        else:
            a = rng.randint(-bound, bound)
            b = rng.randint(-bound, bound)
            while b == 0:
                b = rng.randint(-bound, bound)
            ops.append(f"TWO {a} {b}")
    return build(ops)


def generate():
    rng = random.Random(4002)
    cases = []
    cases.append(("样例", "5\nDEF\nONE 7\nTWO 6 -8\nTWO -12 -18\nTWO 0 -5\n"))
    cases.append(("零与符号边界", build([
        "DEF", "ONE 0", "ONE -1", "ONE 1",
        "TWO 0 1", "TWO 0 -1", "TWO 0 999999999999",
        "TWO 5 -5", "TWO -5 5", "TWO -5 -5", "TWO 5 5"
    ])))
    cases.append(("大公因数约分", build([
        "TWO 1000000000000 500000000000",
        "TWO -999999999999 333333333333",
        "TWO 123456789012 -246913578024",
        "TWO -777777777777 -111111111111"
    ])))
    for i in range(3):
        cases.append((f"中等随机 #{i+1}", gen_random(rng, rng.randint(100, 500), 10000)))
    for i in range(3):
        cases.append((f"大整数随机 #{i+1}", gen_random(rng, rng.randint(1000, 3000), 10**12)))
    cases.append(("最大规模", gen_random(rng, 10000, 10**12)))
    return cases

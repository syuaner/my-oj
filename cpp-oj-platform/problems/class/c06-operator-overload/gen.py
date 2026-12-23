import random


def build(lines):
    return f"{len(lines)}\n" + "\n".join(lines) + "\n"


def rand_frac(rng, bound, nonzero=False):
    a = rng.randint(-bound, bound)
    if nonzero:
        while a == 0:
            a = rng.randint(-bound, bound)
    b = rng.randint(-bound, bound)
    while b == 0:
        b = rng.randint(-bound, bound)
    return f"{a}/{b}"


def gen_random(rng, q, bound):
    ops = ["+", "-", "*", "/", "==", "<"]
    lines = []
    for _ in range(q):
        op = rng.choice(ops)
        f1 = rand_frac(rng, bound)
        f2 = rand_frac(rng, bound, nonzero=(op == "/"))
        lines.append(f"{f1} {op} {f2}")
    return build(lines)


def generate():
    rng = random.Random(4006)
    cases = []
    cases.append(("样例", "6\n1/2 + 1/3\n1/2 - 3/4\n2/3 * -9/4\n3/5 / -6/10\n2/4 == -3/-6\n-1/3 < -1/4\n"))
    cases.append(("零与负分母边界", build([
        "0/5 + 0/-7", "0/3 - 2/-4", "0/1 * -9/3", "0/4 / -3/5",
        "0/2 == 0/-9", "0/1 < 1/-2", "1/-2 < 0/1", "3/-6 == -1/2",
        "-2/-4 < 1/2", "-2/-4 == 1/2"
    ])))
    cases.append(("相等与大小对比", build([
        "100/200 == 50/100", "-100/200 == 50/-100",
        "99/100 < 100/101", "100/101 < 99/100",
        "-100/101 < -99/100", "-99/100 < -100/101"
    ])))
    for i in range(3):
        cases.append((f"中等随机 #{i+1}", gen_random(rng, rng.randint(150, 500), 200)))
    for i in range(3):
        cases.append((f"较大随机 #{i+1}", gen_random(rng, rng.randint(1000, 2500), 5000)))
    cases.append(("最大规模", gen_random(rng, 5000, 10000)))
    return cases

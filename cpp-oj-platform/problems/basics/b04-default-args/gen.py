import random
import string


def rand_word(rng, lo=1, hi=8):
    return "".join(rng.choice(string.ascii_lowercase + string.digits) for _ in range(rng.randint(lo, hi)))


def safe_pow_pair(rng):
    exp = rng.randint(0, 20)
    if exp == 0:
        base = rng.randint(-1000000, 1000000)
    elif exp == 1:
        base = rng.randint(-10**9, 10**9)
    elif exp == 2:
        base = rng.randint(-10**6, 10**6)
    elif exp <= 5:
        base = rng.randint(-100, 100)
    elif exp <= 10:
        base = rng.randint(-15, 15)
    else:
        base = rng.randint(-4, 4)
    return base, exp


def make_case(rng, q):
    lines = [str(q)]
    cmds = ["P1", "P2", "R1", "R2", "R3"]
    seps = ["-", ",", "::", "_", "|"]
    for _ in range(q):
        c = rng.choice(cmds)
        if c == "P1":
            lines.append(f"P1 {rng.randint(-1000000, 1000000)}")
        elif c == "P2":
            b, e = safe_pow_pair(rng)
            lines.append(f"P2 {b} {e}")
        elif c == "R1":
            lines.append(f"R1 {rand_word(rng)}")
        elif c == "R2":
            lines.append(f"R2 {rand_word(rng)} {rng.randint(0, 12)}")
        else:
            lines.append(f"R3 {rand_word(rng)} {rng.randint(0, 12)} {rng.choice(seps)}")
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(1004)
    cases = []
    cases.append(("样例", "5\nP1 7\nP2 2 10\nR1 hi\nR2 ab 3\nR3 ha 3 -\n"))
    cases.append(("零次与负数底", "7\nP1 -9\nP1 0\nP2 0 0\nP2 -3 5\nP2 -2 30\nR2 xyz 0\nR3 xyz 1 ,\n"))
    cases.append(("零与大值", "6\nP1 1000000000\nP2 3 30\nR1 a\nR2 a 1\nR3 a 0 --\nR3 ab 5 ::\n"))
    for i, q in enumerate([30, 100, 200], 1):
        cases.append((f"中等随机 #{i}", make_case(rng, q)))
    for i, q in enumerate([400, 700, 1000], 1):
        cases.append((f"较大随机 #{i}", make_case(rng, q)))
    cases.append(("最大规模", make_case(rng, 2000)))
    return cases

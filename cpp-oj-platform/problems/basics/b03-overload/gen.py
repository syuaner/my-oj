import random
import string


def rand_str(rng, lo=1, hi=12):
    n = rng.randint(lo, hi)
    return "".join(rng.choice(string.ascii_letters + string.digits) for _ in range(n))


def make_case(rng, q):
    lines = [str(q)]
    for _ in range(q):
        t = rng.choice(["I", "D", "S"])
        if t == "I":
            a = rng.randint(-10**9, 10**9)
            b = rng.randint(-10**9, 10**9)
            lines.append(f"I {a} {b}")
        elif t == "D":
            a = rng.randint(-100000, 100000) / 100.0
            b = rng.randint(-100000, 100000) / 100.0
            lines.append(f"D {a:.2f} {b:.2f}")
        else:
            lines.append(f"S {rand_str(rng)} {rand_str(rng)}")
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(1003)
    cases = []
    cases.append(("样例", "3\nI -5 12\nD 3.14 2.71\nS apple banana\n"))
    cases.append(("边界相等与极值", "6\nI -1000000000 -1000000000\nI 0 -1\nD -0.50 -0.25\nD 1.00 1.00\nS abc abcd\nS Z a\n"))
    cases.append(("单类型前缀", "5\nS a aa\nS aa a\nS 9 10\nI 1000000000 -1000000000\nD 999.99 -999.99\n"))
    for i, q in enumerate([50, 200, 500], 1):
        cases.append((f"中等随机 #{i}", make_case(rng, q)))
    for i, q in enumerate([1000, 2000, 3000], 1):
        cases.append((f"较大随机 #{i}", make_case(rng, q)))
    cases.append(("最大规模", make_case(rng, 10000)))
    return cases

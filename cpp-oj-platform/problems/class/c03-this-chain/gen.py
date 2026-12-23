import random
import string

ALPHA = string.ascii_letters + "_-"


def rand_tok(rng, lo=1, hi=8):
    return "".join(rng.choice(ALPHA) for _ in range(rng.randint(lo, hi)))


def build(ops):
    return f"{len(ops)}\n" + "\n".join(ops) + "\n"


def gen_random(rng, q):
    ops = []
    cur_len = 0
    for _ in range(q):
        if cur_len > 300:
            ops.append("SHOW")
            ops.append("CLEAR")
            cur_len = 0
            continue
        r = rng.random()
        if r < 0.35:
            t = rand_tok(rng, 1, 10)
            ops.append(f"S {t}")
            cur_len += len(t)
        elif r < 0.55:
            x = rng.randint(-1000000, 1000000)
            ops.append(f"I {x}")
            cur_len += len(str(x))
        elif r < 0.85:
            s1, s2 = rand_tok(rng, 1, 8), rand_tok(rng, 1, 8)
            x = rng.randint(-100000, 100000)
            ops.append(f"CHAIN {s1} {x} {s2}")
            cur_len += len(s1) + len(str(x)) + len(s2)
        elif r < 0.95:
            ops.append("SHOW")
        else:
            ops.append("CLEAR")
            cur_len = 0
    ops.append("SHOW")
    return build(ops)


def generate():
    rng = random.Random(4003)
    cases = []
    cases.append(("样例", "6\nCHAIN user_ 42 _ok\nSHOW\nI -7\nSHOW\nCLEAR\nSHOW\n"))
    cases.append(("空串与极值整数", build([
        "SHOW", "I 0", "I -1000000000", "I 1000000000", "SHOW", "CLEAR", "CLEAR", "SHOW"
    ])))
    cases.append(("连续链式调用", build([
        "CHAIN a 1 b", "CHAIN c -2 d", "CHAIN e 0 f", "SHOW", "CLEAR", "CHAIN x 99 y", "SHOW"
    ])))
    for i in range(3):
        cases.append((f"中等随机 #{i+1}", gen_random(rng, rng.randint(100, 300))))
    for i in range(3):
        cases.append((f"较大随机 #{i+1}", gen_random(rng, rng.randint(600, 1200))))
    cases.append(("最大规模", gen_random(rng, 2000)))
    return cases

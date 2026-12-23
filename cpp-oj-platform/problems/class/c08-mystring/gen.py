import random
import string

ALPHA = string.ascii_letters + string.digits + "_"


def rand_tok(rng, lo=1, hi=12):
    return "".join(rng.choice(ALPHA) for _ in range(rng.randint(lo, hi)))


def build(ops):
    return f"{len(ops)}\n" + "\n".join(ops) + "\n"


def gen_random(rng, q, max_len=1500):
    ops = []
    slots = [""] * 8
    for i in range(8):
        if i % 3 == 0:
            ops.append(f"DEF {i}")
            slots[i] = ""
        else:
            t = rand_tok(rng, 1, 10)
            ops.append(f"SET {i} {t}")
            slots[i] = t

    while len(ops) < q:
        r = rng.random()
        if r < 0.08:
            i = rng.randrange(8)
            ops.append(f"DEF {i}")
            slots[i] = ""
        elif r < 0.22:
            i = rng.randrange(8)
            t = "-" if rng.random() < 0.15 else rand_tok(rng, 1, 15)
            ops.append(f"SET {i} {t}")
            slots[i] = "" if t == "-" else t
        elif r < 0.34:
            dst, src = rng.randrange(8), rng.randrange(8)
            ops.append(f"COPY {dst} {src}")
            slots[dst] = slots[src]
        elif r < 0.48:
            dst, src = rng.randrange(8), rng.randrange(8)
            ops.append(f"ASSIGN {dst} {src}")
            slots[dst] = slots[src]
        elif r < 0.66:
            dst, a, b = rng.randrange(8), rng.randrange(8), rng.randrange(8)
            if len(slots[a]) + len(slots[b]) <= max_len:
                ops.append(f"ADD {dst} {a} {b}")
                slots[dst] = slots[a] + slots[b]
            else:
                t = rand_tok(rng, 1, 10)
                ops.append(f"SET {dst} {t}")
                slots[dst] = t
        elif r < 0.78:
            i = rng.randrange(8)
            if slots[i]:
                idx = rng.randrange(len(slots[i]))
                ch = rng.choice(ALPHA)
                ops.append(f"MOD {i} {idx} {ch}")
                slots[i] = slots[i][:idx] + ch + slots[i][idx + 1 :]
        elif r < 0.90:
            a, b = rng.randrange(8), rng.randrange(8)
            ops.append(f"EQ {a} {b}")
        else:
            i = rng.randrange(8)
            if len(slots[i]) <= 120:
                ops.append(f"SHOW {i}")
            else:
                ops.append(f"EQ {i} {i}")
    return build(ops[:q])


def generate():
    rng = random.Random(4008)
    cases = []
    cases.append(("样例", "11\nDEF 0\nSHOW 0\nSET 1 hello\nSET 2 _cpp\nADD 3 1 2\nSHOW 3\nCOPY 4 3\nMOD 4 0 H\nSHOW 3\nSHOW 4\nEQ 3 4\n"))
    cases.append(("空串与自赋值边界", build([
        "DEF 0", "SET 1 -", "EQ 0 1", "ASSIGN 0 0", "ADD 2 0 1", "SHOW 2",
        "SET 3 abc", "ASSIGN 3 3", "ADD 3 3 0", "ADD 3 0 3", "SHOW 3",
        "COPY 4 3", "EQ 3 4", "MOD 4 2 Z", "EQ 3 4", "SHOW 3", "SHOW 4"
    ])))
    cases.append(("自我拼接与多次覆盖", build([
        "SET 0 ab", "ADD 0 0 0", "SHOW 0", "ADD 0 0 0", "SHOW 0",
        "ASSIGN 0 0", "SHOW 0", "COPY 1 0", "ADD 2 0 1", "SHOW 2", "EQ 0 1"
    ])))
    for i in range(3):
        cases.append((f"中等随机 #{i+1}", gen_random(rng, rng.randint(100, 200), 300)))
    for i in range(3):
        cases.append((f"较大随机 #{i+1}", gen_random(rng, rng.randint(350, 600), 800)))
    cases.append(("最大规模", gen_random(rng, 1000, 1500)))
    return cases

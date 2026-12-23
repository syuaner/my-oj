import random


def build(ops):
    return f"{len(ops)}\n" + "\n".join(ops) + "\n"


def gen_random(rng, q, max_val=200):
    ops = []
    length = 0
    for _ in range(q):
        r = rng.random()
        if r < 0.45:
            pos = rng.choice([0, length, length + 5, -1, rng.randint(0, max(0, length))])
            val = rng.randint(-max_val, max_val)
            ops.append(f"INS {pos} {val}")
            length += 1
        elif r < 0.72:
            pos = rng.choice([0, max(0, length - 1), length, -1, rng.randint(0, max(0, length))])
            ops.append(f"DEL {pos}")
            if 0 <= pos < length:
                length -= 1
        elif r < 0.90:
            ops.append(f"FIND {rng.randint(-max_val, max_val)}")
        elif r < 0.96:
            ops.append("PRINT")
        else:
            ops.append("CLEAR")
            length = 0
    ops.append("PRINT")
    return build(ops)


def generate():
    rng = random.Random(3005)
    cases = []
    cases.append(("样例", "9\nINS 0 10\nINS 1 20\nINS 1 15\nPRINT\nFIND 15\nDEL 0\nPRINT\nFIND 10\nCLEAR\n"))
    cases.append(("空表与越界", build([
        "PRINT", "DEL 0", "DEL -1", "FIND 5", "CLEAR",
        "INS 100 1", "INS 0 2", "INS 50 3", "PRINT",
        "DEL 3", "DEL -2", "DEL 2", "PRINT", "DEL 0", "DEL 0", "PRINT"
    ])))
    cases.append(("重复值与清空", build([
        "INS 0 7", "INS 0 7", "INS 2 8", "INS 1 7",
        "FIND 7", "DEL 0", "FIND 7", "PRINT", "CLEAR", "PRINT", "FIND 7"
    ])))
    for i in range(3):
        cases.append((f"中等随机 #{i+1}", gen_random(rng, rng.randint(300, 800), max_val=100)))
    for i in range(3):
        cases.append((f"较大随机 #{i+1}", gen_random(rng, rng.randint(1500, 3000), max_val=500)))
    cases.append(("最大规模", gen_random(rng, 5000, max_val=1000)))
    return cases

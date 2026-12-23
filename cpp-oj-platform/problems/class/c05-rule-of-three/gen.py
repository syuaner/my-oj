import random


def build(ops):
    return f"{len(ops)}\n" + "\n".join(ops) + "\n"


def gen_random(rng, q, max_n):
    ops = []
    sizes = [None] * 8
    for i in range(8):
        n = rng.randint(0, min(10, max_n))
        ops.append(f"MAKE {i} {n}")
        sizes[i] = n
    while len(ops) < q:
        r = rng.random()
        if r < 0.12:
            slot = rng.randrange(8)
            n = rng.randint(0, max_n)
            ops.append(f"MAKE {slot} {n}")
            sizes[slot] = n
        elif r < 0.28:
            dst, src = rng.randrange(8), rng.randrange(8)
            ops.append(f"COPY {dst} {src}")
            sizes[dst] = sizes[src]
        elif r < 0.46:
            dst, src = rng.randrange(8), rng.randrange(8)
            ops.append(f"ASSIGN {dst} {src}")
            sizes[dst] = sizes[src]
        elif r < 0.72:
            slot = rng.randrange(8)
            if sizes[slot] > 0:
                idx = rng.randrange(sizes[slot])
                val = rng.randint(-1000000, 1000000)
                ops.append(f"SET {slot} {idx} {val}")
        elif r < 0.88:
            slot = rng.randrange(8)
            if sizes[slot] > 0:
                idx = rng.randrange(sizes[slot])
                ops.append(f"GET {slot} {idx}")
        elif r < 0.95:
            ops.append(f"SIZE {rng.randrange(8)}")
        else:
            slot = rng.randrange(8)
            if sizes[slot] <= 30:
                ops.append(f"DUMP {slot}")
            else:
                ops.append(f"SIZE {slot}")
    return build(ops[:q])


def generate():
    rng = random.Random(4005)
    cases = []
    cases.append(("样例", "10\nMAKE 0 3\nSET 0 0 10\nSET 0 2 30\nCOPY 1 0\nSET 0 0 99\nDUMP 0\nDUMP 1\nASSIGN 1 1\nDUMP 1\nASSIGN 1 0\n"))
    cases.append(("空数组与自赋值", build([
        "MAKE 0 0", "DUMP 0", "SIZE 0", "COPY 1 0", "ASSIGN 0 0", "DUMP 1",
        "MAKE 2 4", "SET 2 1 7", "SET 2 3 -5", "ASSIGN 2 2", "DUMP 2",
        "ASSIGN 0 2", "SET 2 1 100", "DUMP 0", "DUMP 2", "ASSIGN 2 1", "DUMP 2"
    ])))
    cases.append(("链式拷贝与独立修改", build([
        "MAKE 0 5", "SET 0 0 1", "SET 0 4 5",
        "COPY 1 0", "COPY 2 1", "ASSIGN 3 2" if False else "MAKE 3 2",
        "ASSIGN 3 2", "SET 0 0 10", "SET 1 0 20", "SET 2 0 30", "SET 3 0 40",
        "DUMP 0", "DUMP 1", "DUMP 2", "DUMP 3"
    ])))
    for i in range(3):
        cases.append((f"中等随机 #{i+1}", gen_random(rng, rng.randint(120, 300), 50)))
    for i in range(3):
        cases.append((f"较大随机 #{i+1}", gen_random(rng, rng.randint(600, 1200), 300)))
    cases.append(("最大规模", gen_random(rng, 2000, 1000)))
    return cases

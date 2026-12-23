import random


def build(ops):
    return f"{len(ops)}\n" + "\n".join(ops) + "\n"


def gen_random(rng, q, push_prob=0.65):
    ops = []
    sz = 0
    for _ in range(q):
        r = rng.random()
        if r < push_prob or sz == 0:
            if sz == 0 and r < 0.1:
                ops.append("POP")
            elif sz == 0 and r < 0.2:
                ops.append("SIZE")
            else:
                ops.append(f"PUSH {rng.randint(-1000000000, 1000000000)}")
                sz += 1
        elif r < push_prob + 0.15:
            ops.append("POP")
            sz -= 1
        elif r < push_prob + 0.30:
            ops.append(f"GET {rng.randint(0, sz - 1)}")
        else:
            ops.append("SIZE")
    return build(ops)


def generate():
    rng = random.Random(3004)
    cases = []
    cases.append(("样例", "8\nPUSH 10\nPUSH 20\nPUSH 30\nGET 1\nPOP\nSIZE\nPUSH 40\nGET 2\n"))
    cases.append(("空数组 pop 边界", build(["POP", "SIZE", "PUSH 5", "GET 0", "POP", "POP", "SIZE", "PUSH -9", "GET 0"])))
    cases.append(("小规模扩容验证", build([f"PUSH {i}" for i in range(17)] + ["SIZE", "GET 0", "GET 16", "POP", "SIZE"])))
    for i in range(3):
        cases.append((f"中等随机 #{i+1}", gen_random(rng, rng.randint(500, 5000))))
    for n in (10000, 30000, 50000):
        ops = [f"PUSH {rng.randint(-100000, 100000)}" for _ in range(n)]
        ops.append("SIZE")
        for _ in range(20):
            ops.append(f"GET {rng.randint(0, n - 1)}")
        cases.append((f"大批量 push n={n}", build(ops)))
    cases.append(("最大规模混合", gen_random(rng, 100000, push_prob=0.7)))
    return cases

import random


def build(ops):
    return f"{len(ops)}\n" + "\n".join(ops) + "\n"


def gen_random(rng, q, push_prob=0.55):
    ops = []
    sz = 0
    for _ in range(q):
        r = rng.random()
        if r < push_prob:
            ops.append(f"PUSH {rng.randint(-1000000000, 1000000000)}")
            sz += 1
        elif r < push_prob + 0.25:
            ops.append("POP")
            if sz > 0:
                sz -= 1
        elif r < push_prob + 0.35 and sz > 0:
            ops.append("TOP")
        elif r < push_prob + 0.41:
            ops.append("SIZE")
        else:
            ops.append("EMPTY")
    return build(ops)


def generate():
    rng = random.Random(4007)
    cases = []
    cases.append(("样例", "8\nEMPTY\nPUSH 10\nPUSH 20\nTOP\nSIZE\nPOP\nTOP\nEMPTY\n"))
    cases.append(("空栈操作与残余析构", build([
        "POP", "EMPTY", "SIZE", "PUSH 1", "PUSH 2", "PUSH 3", "TOP", "SIZE"
    ])))
    cases.append(("全部入栈不弹出", build([f"PUSH {i}" for i in range(1, 51)] + ["SIZE", "TOP", "EMPTY"])))
    for i in range(3):
        cases.append((f"中等随机 #{i+1}", gen_random(rng, rng.randint(500, 2000))))
    for i in range(3):
        cases.append((f"较大随机 #{i+1}", gen_random(rng, rng.randint(8000, 20000))))
    cases.append(("最大规模", gen_random(rng, 50000, push_prob=0.6)))
    return cases

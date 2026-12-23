import random


def build(ops):
    return f"{len(ops)}\n" + "\n".join(ops) + "\n"


def gen_random(rng, q):
    ops = []
    live_ids = []
    next_id = 0
    for _ in range(q):
        r = rng.random()
        if r < 0.28:
            ops.append("NEW")
            live_ids.append(next_id)
            next_id += 1
        elif r < 0.50 and live_ids:
            src = rng.choice(live_ids)
            ops.append(f"COPY {src}")
            live_ids.append(next_id)
            next_id += 1
        elif r < 0.72 and live_ids:
            idx = rng.randrange(len(live_ids))
            target = live_ids.pop(idx)
            ops.append(f"DEL {target}")
        elif r < 0.86:
            ops.append("SCOPE")
        else:
            ops.append("STAT")
    ops.append("STAT")
    return build(ops)


def generate():
    rng = random.Random(4004)
    cases = []
    cases.append(("样例", "7\nSTAT\nNEW\nCOPY 0\nSCOPE\nSTAT\nDEL 0\nSTAT\n"))
    cases.append(("纯作用域与初始状态", build(["STAT", "SCOPE", "STAT", "SCOPE", "SCOPE", "STAT"])))
    cases.append(("创建删除交替", build([
        "NEW", "COPY 0", "COPY 1", "STAT", "DEL 1", "DEL 1", "STAT", "DEL 0", "DEL 2", "STAT"
    ])))
    for i in range(3):
        cases.append((f"中等随机 #{i+1}", gen_random(rng, rng.randint(150, 500))))
    for i in range(3):
        cases.append((f"较大随机 #{i+1}", gen_random(rng, rng.randint(1000, 2500))))
    cases.append(("最大规模", gen_random(rng, 5000)))
    return cases

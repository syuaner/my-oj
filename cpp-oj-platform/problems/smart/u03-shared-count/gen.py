import random


def format_case(m, cmds):
    return f"{m} {len(cmds)}\n" + "\n".join(cmds) + "\n"


def gen_random(rng, m, q):
    cmds = []
    for _ in range(q):
        r = rng.random()
        if r < 0.22:
            i = rng.randrange(m)
            v = rng.randint(-1000000000, 1000000000)
            cmds.append(f"CREATE {i} {v}")
        elif r < 0.50:
            dst = rng.randrange(m)
            src = rng.randrange(m)
            cmds.append(f"COPY {dst} {src}")
        elif r < 0.65:
            i = rng.randrange(m)
            cmds.append(f"RESET {i}")
        elif r < 0.85:
            i = rng.randrange(m)
            cmds.append(f"COUNT {i}")
        else:
            i = rng.randrange(m)
            cmds.append(f"VAL {i}")
    return format_case(m, cmds)


def generate():
    rng = random.Random(7303)
    cases = []

    # 1: 样例
    cases.append((
        "样例",
        "3 10\nCREATE 0 42\nCOPY 1 0\nCOUNT 0\nCOUNT 2\nVAL 1\nVAL 2\nRESET 0\nCOUNT 1\nCOPY 2 1\nCOUNT 2\n",
    ))

    # 2: 空槽位与自拷贝边界
    cases.append((
        "空槽位与自拷贝",
        format_case(2, [
            "COUNT 0", "VAL 0", "RESET 0", "COPY 0 1", "COPY 0 0",
            "CREATE 0 -99", "COPY 0 0", "COUNT 0", "VAL 0",
            "COPY 1 0", "COUNT 0", "COUNT 1",
            "CREATE 0 7", "COUNT 0", "COUNT 1", "VAL 0", "VAL 1",
            "COPY 1 0", "COUNT 0", "VAL 1",
        ]),
    ))

    # 3: 全槽位共享再逐一释放
    cmds3 = ["CREATE 0 12345"]
    for i in range(1, 6):
        cmds3.append(f"COPY {i} 0")
    cmds3.append("COUNT 0")
    for i in range(6):
        cmds3.append(f"RESET {i}")
        cmds3.append(f"COUNT {min(i + 1, 5)}")
    cmds3.append("VAL 5")
    cases.append(("共享后逐一释放", format_case(6, cmds3)))

    # 4-6: 中等随机
    cases.append(("中等随机 1", gen_random(rng, 10, 400)))
    cases.append(("中等随机 2", gen_random(rng, 25, 1500)))
    cases.append(("中等随机 3", gen_random(rng, 50, 3000)))

    # 7-9: 较大规模
    cases.append(("较大规模 1", gen_random(rng, 100, 15000)))
    cases.append(("较大规模 2", gen_random(rng, 300, 30000)))
    cases.append(("较大规模 3", gen_random(rng, 500, 40000)))

    # 10: 最大规模
    cases.append(("最大规模", gen_random(rng, 1000, 100000)))

    return cases

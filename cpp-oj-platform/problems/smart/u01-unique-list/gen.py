import random


def format_cmds(cmds):
    return f"{len(cmds)}\n" + "\n".join(cmds) + "\n"


def gen_random(rng, q, max_len=2000, dump_prob=0.1, rev_prob=0.15):
    cmds = []
    cur_len = 0
    for _ in range(q - 1):
        r = rng.random()
        if r < dump_prob:
            cmds.append("DUMP")
        elif r < dump_prob + rev_prob:
            cmds.append("REV")
        elif cur_len < max_len and (cur_len == 0 or rng.random() < 0.65):
            v = rng.randint(-1000000, 1000000)
            cmds.append(f"PUSH {v}")
            cur_len += 1
        else:
            cmds.append("POP")
            if cur_len > 0:
                cur_len -= 1
    cmds.append("DUMP")
    return format_cmds(cmds)


def generate():
    rng = random.Random(7101)
    cases = []

    # 1: 样例
    cases.append(("样例", "7\nPUSH 1\nPUSH 2\nPUSH 3\nDUMP\nREV\nPOP\nDUMP\n"))

    # 2: 空链表边界
    cases.append((
        "空链表边界",
        format_cmds(["DUMP", "POP", "REV", "DUMP", "PUSH 42", "REV", "DUMP", "POP", "POP", "DUMP"]),
    ))

    # 3: 删空后重建与连续反转
    cases.append((
        "删空重建",
        format_cmds([
            "PUSH -5", "PUSH 0", "PUSH 7", "REV", "REV", "DUMP",
            "POP", "POP", "POP", "POP", "DUMP",
            "PUSH 100", "PUSH 200", "REV", "DUMP",
        ]),
    ))

    # 4-6: 中等随机
    for idx, q in enumerate([100, 250, 400], start=4):
        cases.append((f"中等随机 q={q}", gen_random(rng, q, max_len=300, dump_prob=0.12, rev_prob=0.18)))

    # 7-9: 高频反转与删空重插
    cases.append(("高频反转", gen_random(rng, 1000, max_len=600, dump_prob=0.05, rev_prob=0.35)))
    cases.append(("交替插删", gen_random(rng, 1500, max_len=800, dump_prob=0.04, rev_prob=0.15)))

    cmds9 = []
    for round_i in range(4):
        for j in range(250):
            cmds9.append(f"PUSH {round_i * 1000 + j}")
        cmds9.append("REV")
        cmds9.append("DUMP")
        for _ in range(250):
            cmds9.append("POP")
        cmds9.append("DUMP")
    cases.append(("多轮建链与清空", format_cmds(cmds9)))

    # 10: 最大规模（q = 4000, 链表长度 <= 2000）
    cmds10 = []
    for i in range(2000):
        cmds10.append(f"PUSH {rng.randint(-1000000, 1000000)}")
    cmds10.append("REV")
    cmds10.append("DUMP")
    for _ in range(500):
        cmds10.append("POP")
    cmds10.append("REV")
    cmds10.append("DUMP")
    for _ in range(500):
        cmds10.append(f"PUSH {rng.randint(-1000000, 1000000)}")
    while len(cmds10) < 3999:
        r = rng.random()
        if r < 0.2:
            cmds10.append("REV")
        else:
            cmds10.append("POP")
    cmds10.append("DUMP")
    cases.append(("最大规模", format_cmds(cmds10)))

    return cases

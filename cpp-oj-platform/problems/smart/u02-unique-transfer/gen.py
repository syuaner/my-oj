import random


NAMES = [
    "build", "test", "lint", "pack", "deploy", "sync", "scan",
    "parse", "index", "cache", "clean", "audit", "serve", "check",
]


def format_cmds(cmds):
    return f"{len(cmds)}\n" + "\n".join(cmds) + "\n"


def gen_random(rng, q, show_limit=20000):
    cmds = []
    sizes = [0, 0]
    total_shown = 0
    next_id = 1
    for _ in range(q - 2):
        r = rng.random()
        if r < 0.02 and total_shown + max(sizes) <= show_limit:
            idx = rng.randint(0, 1)
            cmds.append(f"SHOW {idx}")
            total_shown += sizes[idx]
        elif r < 0.48:
            idx = rng.randint(0, 1)
            name = f"{rng.choice(NAMES)}_{rng.randint(1, 99)}"
            cmds.append(f"ADD {idx} {next_id} {name}")
            next_id += 1
            sizes[idx] += 1
        elif r < 0.78:
            frm = rng.randint(0, 1)
            to = rng.randint(0, 1)
            cmds.append(f"MOVE {frm} {to}")
            if sizes[frm] > 0 and frm != to:
                sizes[frm] -= 1
                sizes[to] += 1
        else:
            idx = rng.randint(0, 1)
            cmds.append(f"DROP {idx}")
            if sizes[idx] > 0:
                sizes[idx] -= 1
    cmds.append("SHOW 0")
    cmds.append("SHOW 1")
    return format_cmds(cmds)


def generate():
    rng = random.Random(7202)
    cases = []

    # 1: 样例
    cases.append((
        "样例",
        "8\nADD 0 101 build\nADD 0 102 test\nADD 1 201 deploy\nMOVE 0 1\nSHOW 0\nSHOW 1\nDROP 1\nSHOW 1\n",
    ))

    # 2: 空队列与自转移
    cases.append((
        "空队列边界",
        format_cmds([
            "SHOW 0", "SHOW 1", "DROP 0", "DROP 1", "MOVE 0 1", "MOVE 1 0",
            "ADD 0 1 init", "MOVE 0 0", "SHOW 0", "MOVE 0 1", "SHOW 0", "SHOW 1",
            "DROP 1", "DROP 1", "SHOW 1",
        ]),
    ))

    # 3: 反复来回转移
    cmds3 = [
        "ADD 0 10 alpha", "ADD 0 20 beta", "ADD 1 30 gamma",
        "MOVE 0 1", "MOVE 0 1", "SHOW 0", "SHOW 1",
        "MOVE 1 0", "MOVE 1 0", "MOVE 1 0", "SHOW 0", "SHOW 1",
        "DROP 0", "SHOW 0",
    ]
    cases.append(("反复转移", format_cmds(cmds3)))

    # 4-6: 中等随机
    for q in [200, 800, 2000]:
        cases.append((f"中等随机 q={q}", gen_random(rng, q)))

    # 7-9: 大量转移与丢弃
    for q in [5000, 12000, 20000]:
        cases.append((f"较大随机 q={q}", gen_random(rng, q, show_limit=18000)))

    # 10: 最大规模 q = 50000
    cases.append(("最大规模", gen_random(rng, 50000, show_limit=18000)))

    return cases

import random


def make_case(ops):
    return f"{len(ops)}\n" + "\n".join(ops) + "\n"


def generate():
    rng = random.Random(5301)
    cases = []
    cases.append(("样例", "2\nSTACK\nHEAP\n"))
    cases.append(("仅 BASE", make_case(["BASE", "BASE", "BASE"])))
    cases.append(("仅 STACK", make_case(["STACK", "STACK"])))
    cases.append(("仅 HEAP", make_case(["HEAP", "HEAP", "HEAP"])))
    cases.append(("BATCH 小规模", make_case(["BATCH 3", "BASE", "BATCH 2"])))
    cases.append(("混合序列 #1", make_case(["BASE", "STACK", "HEAP", "BATCH 4", "STACK"])))
    cases.append(("混合序列 #2", make_case(["HEAP", "BATCH 1", "BASE", "BATCH 5", "HEAP"])))

    for idx, q in enumerate([30, 80], 1):
        ops = []
        for _ in range(q):
            choice = rng.choice(["STACK", "HEAP", "BASE", "BATCH"])
            if choice == "BATCH":
                ops.append(f"BATCH {rng.randint(1, 5)}")
            else:
                ops.append(choice)
        cases.append((f"随机中等 #{idx}", make_case(ops)))

    ops = []
    for _ in range(200):
        choice = rng.choice(["STACK", "HEAP", "BASE", "BATCH"])
        if choice == "BATCH":
            ops.append(f"BATCH {rng.randint(1, 6)}")
        else:
            ops.append(choice)
    cases.append(("最大规模 q=200", make_case(ops)))
    return cases

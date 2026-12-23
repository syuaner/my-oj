import random


def make_case(ops1, ops2):
    return (
        f"{len(ops1)}\n" + "\n".join(ops1) + "\n"
        + f"{len(ops2)}\n" + "\n".join(ops2) + "\n"
    )


def gen_ops(rng, q, is_str=False):
    ops = []
    for i in range(q):
        op = rng.choices(["PUSH", "POP", "TOP", "SIZE", "EMPTY"], weights=[40, 28, 16, 8, 8])[0]
        if op == "PUSH":
            val = f"str_{rng.randint(1, 9999)}" if is_str else str(rng.randint(-100000, 100000))
            ops.append(f"PUSH {val}")
        else:
            ops.append(op)
    return ops


def generate():
    rng = random.Random(6501)
    cases = []
    cases.append((
        "样例",
        "6\nEMPTY\nTOP\nPUSH 10\nPUSH 20\nTOP\nSIZE\n5\nPUSH hello\nTOP\nPOP\nPOP\nEMPTY\n",
    ))
    cases.append((
        "连续空栈异常",
        make_case(
            ["POP", "TOP", "EMPTY", "SIZE", "POP", "TOP"],
            ["TOP", "POP", "SIZE", "EMPTY", "TOP"],
        ),
    ))
    cases.append((
        "反复清空再入栈",
        make_case(
            ["PUSH 1", "POP", "POP", "PUSH 2", "PUSH 3", "TOP", "POP", "TOP", "POP", "TOP"],
            ["PUSH a", "PUSH b", "POP", "POP", "POP", "PUSH c", "TOP", "SIZE"],
        ),
    ))
    cases.append((
        "单调入栈后全部出栈",
        make_case(
            [f"PUSH {i}" for i in range(1, 21)] + ["SIZE", "EMPTY"] + ["TOP", "POP"] * 21,
            [f"PUSH w{i}" for i in range(1, 16)] + ["TOP", "POP"] * 16 + ["EMPTY"],
        ),
    ))

    for idx in range(3):
        q1 = rng.randint(100, 500)
        q2 = rng.randint(100, 500)
        cases.append((f"中等随机 #{idx + 1}", make_case(gen_ops(rng, q1, False), gen_ops(rng, q2, True))))

    for idx, q in enumerate([3000, 10000], 1):
        cases.append((f"较大规模 q={q}", make_case(gen_ops(rng, q, False), gen_ops(rng, q, True))))

    cases.append(("最大规模 q=50000", make_case(gen_ops(rng, 50000, False), gen_ops(rng, 50000, True))))
    return cases

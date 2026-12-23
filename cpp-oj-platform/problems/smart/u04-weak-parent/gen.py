import random


def build_case(root_id, edges, queries):
    n = len(edges) + 1
    q = len(queries)
    lines = [f"{n} {q} {root_id}"]
    for p, cid in edges:
        lines.append(f"{p} {cid}")
    for op, idx in queries:
        lines.append(f"{op} {idx}")
    return "\n".join(lines) + "\n"


def gen_random_tree(rng, n, q, mode="random"):
    root_id = rng.randint(-1000000, 1000000)
    edges = []
    depths = [0]
    for i in range(1, n):
        if mode == "chain":
            p = i - 1
        elif mode == "star":
            p = 0 if rng.random() < 0.85 else rng.randrange(i)
        elif mode == "deep":
            lo = max(0, i - 5)
            p = rng.randint(lo, i - 1)
            if depths[p] >= 999:
                p = rng.randrange(min(i, 50))
        else:
            p = rng.randrange(i)
            if depths[p] >= 999:
                p = 0
        depths.append(depths[p] + 1)
        edges.append((p, rng.randint(-1000000, 1000000)))

    queries = []
    for _ in range(q):
        op = "D" if rng.random() < 0.55 else "P"
        idx = rng.randrange(n)
        queries.append((op, idx))
    return build_case(root_id, edges, queries)


def generate():
    rng = random.Random(7404)
    cases = []

    # 1: 样例
    cases.append((
        "样例",
        "5 4 10\n0 20\n0 30\n1 40\n3 50\nD 0\nD 4\nP 4\nP 2\n",
    ))

    # 2: 单节点根
    cases.append((
        "单节点根",
        build_case(999, [], [("D", 0), ("P", 0)]),
    ))

    # 3: 短链
    edges3 = [(i - 1, -10 * i) for i in range(1, 8)]
    queries3 = [("D", 0), ("D", 7), ("P", 7), ("P", 3), ("D", 4)]
    cases.append(("短链", build_case(0, edges3, queries3)))

    # 4-6: 中等随机多叉树
    cases.append(("中等随机树 1", gen_random_tree(rng, 50, 80, "random")))
    cases.append(("中等随机树 2", gen_random_tree(rng, 120, 150, "random")))
    cases.append(("中等随机树 3", gen_random_tree(rng, 200, 250, "deep")))

    # 7-9: 较深树与宽树
    cases.append(("宽星形树", gen_random_tree(rng, 800, 800, "star")))
    cases.append(("较深树", gen_random_tree(rng, 600, 600, "deep")))
    cases.append(("链状树 n=500", gen_random_tree(rng, 500, 200, "chain")))

    # 10: 最大规模 n=2000, q=2000
    cases.append(("最大规模", gen_random_tree(rng, 2000, 2000, "random")))

    return cases

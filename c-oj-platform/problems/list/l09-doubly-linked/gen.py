import random


def build_case(rng, n, q):
    vals = rng.sample(range(1, 10 ** 9), n)
    current = list(vals)
    used = set(vals)
    ops = []
    for _ in range(q):
        r = rng.random()
        if r < 0.25 and len(current) > 0:
            x = rng.choice(current)
            while True:
                y = rng.randint(1, 10 ** 9)
                if y not in used:
                    used.add(y)
                    break
            current.insert(current.index(x), y)
            ops.append("L %d %d" % (x, y))
        elif r < 0.5 and len(current) > 0:
            x = rng.choice(current)
            while True:
                y = rng.randint(1, 10 ** 9)
                if y not in used:
                    used.add(y)
                    break
            current.insert(current.index(x) + 1, y)
            ops.append("R %d %d" % (x, y))
        elif r < 0.7 and len(current) > 1:
            x = rng.choice(current)
            current.remove(x)
            ops.append("D %d" % x)
        else:
            k = rng.randint(1, len(current))
            ops.append("Q %d" % k)
    lines = ["%d %d" % (n, q), " ".join(map(str, vals))]
    lines.extend(ops)
    return "\n".join(lines) + "\n", current, ops


def generate():
    rng = random.Random(309)
    cases = []
    cases.append(("样例", "4 5\n10 20 30 40\nQ 2\nL 20 15\nR 30 35\nD 10\nQ 5\n"))
    cases.append(("n=1 只查询", "1 3\n42\nQ 1\nL 42 7\nQ 1\n"))
    cases.append(("只在左侧插入", "3 3\n1 2 3\nL 1 0\nL 2 9\nQ 4\n"))
    for _ in range(3):
        text, cur, ops = build_case(rng, rng.randint(2, 20), rng.randint(5, 30))
        cases.append(("小规模随机", text))
    for _ in range(2):
        text, cur, ops = build_case(rng, 2000, 2000)
        cases.append(("n=q=2000", text))
    text, cur, ops = build_case(rng, 5000, 5000)
    cases.append(("n=q=5000", text))
    text, cur, ops = build_case(rng, 5000, 5000)
    cases.append(("n=q=5000 第二次", text))
    return cases

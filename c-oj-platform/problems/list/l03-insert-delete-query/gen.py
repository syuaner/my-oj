import random


def build_case(rng, n, q):
    vals = rng.sample(range(1, 10 ** 9), n)
    current = list(vals)
    op_lines = []
    used = set(vals)
    for _ in range(q):
        r = rng.random()
        if r < 0.4 and len(current) > 0:
            x = rng.choice(current)
            while True:
                y = rng.randint(1, 10 ** 9)
                if y not in used:
                    used.add(y)
                    break
            pos = current.index(x)
            current.insert(pos + 1, y)
            op_lines.append("I %d %d" % (x, y))
        elif r < 0.6 and len(current) > 1:
            x = rng.choice(current)
            current.remove(x)
            op_lines.append("D %d" % x)
        else:
            k = rng.randint(1, len(current))
            op_lines.append("Q %d" % k)
    lines = ["%d %d" % (n, q), " ".join(map(str, current if False else vals))]
    lines.extend(op_lines)
    return "\n".join(lines) + "\n", current, op_lines


def generate():
    rng = random.Random(303)
    cases = []
    cases.append(("样例", "5 4\n10 20 30 40 50\nQ 3\nI 20 25\nD 40\nQ 5\n"))
    cases.append(("n=1 只查询", "1 3\n42\nQ 1\nI 42 7\nQ 2\n"))
    cases.append(("只删除到尾", "3 2\n1 2 3\nD 1\nD 2\n"))
    for _ in range(3):
        n = rng.randint(2, 30)
        q = rng.randint(5, 30)
        text, cur, ops = build_case(rng, n, q)
        cases.append(("小规模随机", text))
    for _ in range(2):
        text, cur, ops = build_case(rng, 2000, 2000)
        cases.append(("n=q=2000", text))
    text, cur, ops = build_case(rng, 5000, 5000)
    cases.append(("n=q=5000", text))
    text, cur, ops = build_case(rng, 5000, 5000)
    cases.append(("n=q=5000 第二次", text))
    return cases

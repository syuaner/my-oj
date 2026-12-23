import random


def make_case(rng, n, q):
    arr = [rng.randint(-5000, 5000) for _ in range(n)]
    lines = [f"{n} {q}", " ".join(map(str, arr))]
    cmds = ["ADD", "SET", "ZERO", "INCMAX"]
    for _ in range(q):
        c = rng.choice(cmds)
        if c == "ADD":
            idx = rng.randint(-3, n + 2)
            v = rng.randint(-1000, 1000)
            lines.append(f"ADD {idx} {v}")
        elif c == "SET":
            idx = rng.randint(-3, n + 2)
            v = rng.randint(-5000, 5000)
            lines.append(f"SET {idx} {v}")
        elif c == "ZERO":
            lines.append("ZERO")
        else:
            v = rng.randint(-1000, 1000)
            lines.append(f"INCMAX {v}")
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(2004)
    cases = []
    cases.append(("样例", "4 5\n5 9 9 2\nADD 1 3\nZERO\nADD 99 10\nZERO\nSET -1 7\n"))
    cases.append(("单元素与越界", "1 5\n-10\nADD -5 3\nINCMAX 20\nADD 1 5\nZERO\nSET 0 42\n"))
    cases.append(("多相同最大值顺序", "5 6\n10 10 10 10 10\nZERO\nZERO\nINCMAX -5\nZERO\nZERO\nADD 5 1\n"))
    for i, (n, q) in enumerate([(20, 50), (50, 100), (100, 200)], 1):
        cases.append((f"中等随机 #{i}", make_case(rng, n, q)))
    for i, (n, q) in enumerate([(300, 500), (600, 1000), (1000, 1500)], 1):
        cases.append((f"较大随机 #{i}", make_case(rng, n, q)))
    cases.append(("最大规模", make_case(rng, 2000, 3000)))
    return cases

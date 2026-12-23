import random
import string


def rand_str(rng, lo=5, hi=40):
    alpha = string.ascii_letters + string.digits
    return "".join(rng.choice(alpha) for _ in range(rng.randint(lo, hi)))


def make_case(rng, n, q):
    arr = [rng.randint(-10000, 10000) for _ in range(n)]
    lines = [f"{n} {q}", " ".join(map(str, arr))]
    for _ in range(q):
        cmd = rng.choice(["SUM", "FILL", "FIND"])
        if cmd == "SUM":
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            lines.append(f"SUM {l} {r}")
        elif cmd == "FILL":
            l = rng.randint(0, n)
            length = rng.randint(0, n - l)
            v = rng.randint(-10000, 10000)
            lines.append(f"FILL {l} {length} {v}")
        else:
            s = rand_str(rng)
            c = rng.choice(string.ascii_letters + string.digits)
            lines.append(f"FIND {s} {c}")
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(2006)
    cases = []
    cases.append(("样例", "5 5\n1 2 3 4 5\nSUM 0 5\nFILL 1 3 10\nSUM 0 5\nFIND hello l\nFIND hello z\n"))
    cases.append(("空区间与边界查找", "3 7\n-10 20 -30\nSUM 2 2\nFILL 1 0 99\nSUM 0 3\nFIND a a\nFIND a b\nFIND abcde e\nFIND abcde a\n"))
    cases.append(("全填充与重复字符", "4 5\n1 2 3 4\nFILL 0 4 -10000\nSUM 0 4\nFIND banana a\nFIND banana n\nFIND banana x\n"))
    for i, (n, q) in enumerate([(30, 60), (100, 150), (200, 300)], 1):
        cases.append((f"中等随机 #{i}", make_case(rng, n, q)))
    for i, (n, q) in enumerate([(800, 600), (1500, 1000), (2000, 1500)], 1):
        cases.append((f"较大随机 #{i}", make_case(rng, n, q)))
    cases.append(("最大规模", make_case(rng, 5000, 3000)))
    return cases

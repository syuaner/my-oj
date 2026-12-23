import random
import string


def rand_name(rng, used):
    while True:
        name = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(3, 8)))
        if name not in used:
            used.add(name)
            return name


def block(rng, n, low=0, high=750):
    used = set()
    lines = [str(n)]
    for _ in range(n):
        lines.append("%s %d" % (rand_name(rng, used), rng.randint(low, high)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(102)
    cases = []
    cases.append(("样例", "4\namy 600\nbob 640\ncarl 600\ndave 590\n"))
    cases.append(("n=1", "1\nonly 750\n"))
    cases.append(("全部分数相同", "5\nbbb 500\naaa 500\nccc 500\neee 500\nddd 500\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng, rng.randint(5, 12), 600, 750)))
    for _ in range(3):
        cases.append(("中等规模随机", block(rng, rng.randint(100, 500), 300, 700)))
    lines = ["2000"]
    used = set()
    for _ in range(2000):
        lines.append("%s %d" % (rand_name(rng, used), rng.randint(650, 750)))
    cases.append(("最大规模 / 大范围同分", "\n".join(lines) + "\n"))
    return cases

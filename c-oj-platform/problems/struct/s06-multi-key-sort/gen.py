import random
import string


def rand_name(rng, used):
    while True:
        name = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(3, 8)))
        if name not in used:
            used.add(name)
            return name


def block(rng, n, cls_max=20, score_max=750):
    used = set()
    lines = [str(n)]
    for _ in range(n):
        lines.append("%s %d %d" % (rand_name(rng, used), rng.randint(1, cls_max),
                                   rng.randint(0, score_max)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(106)
    cases = []
    cases.append(("样例", "4\namy 2 600\nbob 1 500\ncarl 2 600\ndave 1 500\n"))
    cases.append(("n=1", "1\nsolo 3 0\n"))
    cases.append(("同班同分只比姓名", block(rng, 6, 1, 500)))
    for _ in range(3):
        cases.append(("小规模随机", block(rng, rng.randint(10, 50))))
    for _ in range(2):
        cases.append(("中等规模随机", block(rng, 5000)))
    cases.append(("n=20000", block(rng, 20000)))
    cases.append(("同班同分的极值", block(rng, 20000, 1, 500)))
    return cases

import random
import string


def rand_name(rng, used):
    while True:
        name = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(3, 8)))
        if name not in used:
            used.add(name)
            return name


def block(rng, n):
    used = set()
    lines = [str(n)]
    for _ in range(n):
        lines.append("%s %d %d" % (rand_name(rng, used), rng.randint(0, 750),
                                   rng.randint(1, 100)))
    lines.append(str(rng.randint(1, 3)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(215)
    cases = []
    cases.append(("样例（key=1）", "3\namy 600 20\nbob 700 19\ncid 600 18\n1\n"))
    cases.append(("n=1", "1\nsolo 0 1\n3\n"))
    cases.append(("key=2 小数据", "4\nzzz 100 30\naaa 200 30\nmmm 150 20\nbbb 300 10\n2\n"))
    cases.append(("key=3 小数据", "4\nzzz 100 30\naaa 200 30\nmmm 150 20\nbbb 300 10\n3\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng, rng.randint(5, 50))))
    cases.append(("n=10000 key=1", block(rng, 10000)))
    cases.append(("n=20000 key=2", block(rng, 20000)))
    cases.append(("n=20000 key=3", block(rng, 20000)))
    return cases

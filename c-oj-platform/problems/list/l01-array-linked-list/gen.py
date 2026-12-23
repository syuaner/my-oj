import random


def build(perm, head_first=True):
    n = len(perm)
    nxt = {}
    for i in range(n):
        nxt[perm[i]] = perm[i + 1] if i + 1 < n else 0
    lines = ["%d %d" % (n, perm[0])]
    for i in range(1, n + 1):
        lines.append("%d %d" % (i, nxt[i]))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(301)
    cases = []
    cases.append(("样例", "5 3\n1 0\n2 4\n3 2\n4 5\n5 1\n"))
    cases.append(("n=1", "1 1\n1 0\n"))
    cases.append(("两人队伍", "2 2\n1 0\n2 1\n"))
    for _ in range(3):
        perm = list(range(1, rng.randint(10, 30) + 1))
        rng.shuffle(perm)
        cases.append(("随机队列", build(perm)))
    for _ in range(2):
        perm = list(range(1, 10001))
        rng.shuffle(perm)
        cases.append(("10000 人", build(perm)))
    perm = list(range(1, 20001))
    rng.shuffle(perm)
    cases.append(("20000 人", build(perm)))
    perm = list(range(1, 20001))
    cases.append(("20000 人顺序队列", build(perm)))
    return cases

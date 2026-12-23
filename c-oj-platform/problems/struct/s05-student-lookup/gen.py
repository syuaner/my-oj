import random
import string


def generate():
    rng = random.Random(105)
    cases = []

    def build(n, q, miss_ratio=0.3):
        ids = rng.sample(range(1, 10 ** 9), n)
        lines = [str(n)]
        for i, sid in enumerate(ids):
            name = "".join(rng.choice(string.ascii_letters) for _ in range(rng.randint(3, 10)))
            lines.append("%d %s" % (sid, name))
        lines.append(str(q))
        for _ in range(q):
            if rng.random() < miss_ratio:
                lines.append(str(rng.randint(1, 10 ** 9)))
            else:
                lines.append(str(rng.choice(ids)))
        return "\n".join(lines) + "\n"

    cases.append(("样例", "3\n1001 Amy\n1002 Bob\n1003 Cid\n4\n1002\n9999\n1001\n1003\n"))
    cases.append(("n=q=1 查不到", build(1, 1, 1.0)))
    cases.append(("n=q=1 查得到", build(1, 1, 0.0)))
    for _ in range(3):
        cases.append(("小规模随机", build(rng.randint(3, 20), rng.randint(3, 20))))
    for _ in range(2):
        cases.append(("中等规模随机", build(1000, 1000)))
    cases.append(("n=q=2000 大量查不到", build(2000, 2000, 0.8)))
    cases.append(("n=q=2000 全部命中", build(2000, 2000, 0.0)))
    return cases

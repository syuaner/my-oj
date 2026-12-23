import random
import string


def generate():
    rng = random.Random(108)
    cases = []

    def build(n, m, update_ratio=0.5):
        ids = rng.sample(range(1, 10 ** 9), n)
        records = []
        lines = [str(n)]
        for sid in ids:
            name = "".join(rng.choice(string.ascii_letters) for _ in range(rng.randint(3, 10)))
            score = rng.randint(0, 100)
            lines.append("%d %s %d" % (sid, name, score))
            records.append([sid, score])
        lines.append(str(m))
        for _ in range(m):
            if rng.random() < update_ratio:
                idx = rng.randrange(n)
                x = rng.randint(0, 100)
                lines.append("U %d %d" % (records[idx][0], x))
                records[idx][1] = x
            else:
                lines.append("Q %d" % rng.choice(ids))
        return "\n".join(lines) + "\n"

    cases.append(("样例", "3\n101 Amy 90\n102 Bob 80\n103 Cid 70\n4\nQ 102\nU 102 95\nQ 101\nU 103 100\n"))
    cases.append(("n=m=1 只查询", build(1, 1, 0.0)))
    cases.append(("只修改不查询", build(5, 5, 1.0)))
    for _ in range(3):
        cases.append(("小规模随机", build(rng.randint(3, 20), rng.randint(5, 20))))
    for _ in range(2):
        cases.append(("中等规模随机", build(1000, 1000)))
    cases.append(("最大规模 / 大量修改", build(5000, 5000, 0.8)))
    cases.append(("同分取小学号", "3\n9 Alice 80\n3 Bob 80\n5 Cid 70\n1\nQ 9\n"))
    return cases

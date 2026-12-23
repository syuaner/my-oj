import random


def build(rng, rects):
    lines = [str(len(rects))]
    for x1, y1, x2, y2 in rects:
        lines.append("%d %d %d %d" % (x1, y1, x2, y2))
    return "\n".join(lines) + "\n"


def random_rects(rng, n, limit=10000, max_size=2000):
    out = []
    for _ in range(n):
        x1 = rng.randint(0, limit - 1)
        y1 = rng.randint(0, limit - 1)
        x2 = min(limit, x1 + rng.randint(1, max_size))
        y2 = min(limit, y1 + rng.randint(1, max_size))
        if x2 == x1 or y2 == y1:
            x2, y2 = x1 + 1, y1 + 1
        out.append((x1, y1, x2, y2))
    return out


def generate():
    rng = random.Random(110)
    cases = []
    cases.append(("样例", "2\n0 0 2 2\n1 1 3 3\n"))
    cases.append(("单个矩形", "1\n5 5 9 12\n"))
    cases.append(("完全相同的两个矩形", "2\n0 0 4 4\n0 0 4 4\n"))
    cases.append(("互不相交", "3\n0 0 1 1\n10 10 11 11\n20 0 21 5\n"))
    cases.append(("一个包含另一个", "2\n0 0 100 100\n10 10 20 20\n"))
    for _ in range(2):
        cases.append(("随机小数据", build(rng, random_rects(rng, rng.randint(3, 10), 50, 20))))
    cases.append(("随机 20 个", build(rng, random_rects(rng, 20))))
    cases.append(("100 个大量重叠", build(rng, random_rects(rng, 100, 1000, 300))))
    cases.append(("100 个铺满边界", build(rng, random_rects(rng, 100, 10000, 5000))))
    return cases

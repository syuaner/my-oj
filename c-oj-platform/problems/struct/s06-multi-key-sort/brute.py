def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    rows = []
    for i in range(1, n + 1):
        name, cls, score = lines[i].split()
        rows.append((int(cls), -int(score), name))
    rows.sort()
    return "".join("%d %s %d\n" % (c, name, -s) for c, s, name in rows)

def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    rows = []
    for i in range(1, n + 1):
        name, score = lines[i].split()
        rows.append((name, int(score)))
    rows.sort(key=lambda r: (-r[1], r[0]))
    return "".join("%s %d\n" % (name, score) for name, score in rows)

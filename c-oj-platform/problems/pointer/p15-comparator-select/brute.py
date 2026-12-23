def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    rows = []
    for i in range(1, n + 1):
        name, score, age = lines[i].split()
        rows.append((name, int(score), int(age)))
    key = int(lines[n + 1])
    if key == 1:
        rows.sort(key=lambda r: (-r[1], r[0]))
    elif key == 2:
        rows.sort(key=lambda r: (r[2], r[0]))
    else:
        rows.sort(key=lambda r: r[0])
    return "".join("%s %d %d\n" % r for r in rows)

def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    best_name, best_total = None, -1
    for i in range(1, n + 1):
        name, a, b, c = lines[i].split()
        total = int(a) + int(b) + int(c)
        if total > best_total:
            best_name, best_total = name, total
    return "%s %d\n" % (best_name, best_total)

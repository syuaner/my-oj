def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = list(map(int, lines[1].split()))[:n]
    m = max(vals)
    return "%d %d\n" % (m, vals.index(m))

def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = list(map(int, lines[1].split()))[:n]
    return "%d %d %d\n" % (sum(vals), max(vals), min(vals))

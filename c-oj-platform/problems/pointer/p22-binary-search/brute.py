def solve(text):
    lines = text.strip().split("\n")
    n, q = map(int, lines[0].split())
    vals = list(map(int, lines[1].split()))[:n]
    out = []
    for i in range(q):
        x = int(lines[2 + i])
        try:
            out.append(str(vals.index(x)))
        except ValueError:
            out.append("-1")
    return "\n".join(out) + "\n"

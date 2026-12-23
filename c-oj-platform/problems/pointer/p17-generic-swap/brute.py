def solve(text):
    lines = text.strip().split("\n")
    typ, n = lines[0].split()
    n = int(n)
    if typ == "i":
        vals = list(map(int, lines[1].split()))[:n]
    else:
        vals = [float(x) for x in lines[1].split()[:n]]
    i, j = map(int, lines[2].split())
    vals[i - 1], vals[j - 1] = vals[j - 1], vals[i - 1]
    if typ == "i":
        return " ".join(map(str, vals)) + "\n"
    return " ".join("%.2f" % v for v in vals) + "\n"

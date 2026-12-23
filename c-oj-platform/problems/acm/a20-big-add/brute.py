def solve(text):
    lines = text.strip().split("\n")
    T = int(lines[0])
    out = []
    for k in range(1, T + 1):
        a, b = lines[k].split()
        out.append("Case %d:" % k)
        out.append("%s + %s = %d" % (a, b, int(a) + int(b)))
    return "\n".join(out) + "\n"

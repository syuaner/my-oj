import math


def solve(text):
    out = []
    for line in text.strip().split("\n"):
        n, m = line.split()
        n = float(n)
        m = int(m)
        total = 0.0
        x = n
        for _ in range(m):
            total += x
            x = math.sqrt(x)
        out.append("%.2f" % total)
    return "\n".join(out) + "\n"

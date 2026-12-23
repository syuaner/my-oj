import math


def solve(text):
    out = []
    for line in text.strip().split("\n"):
        x1, y1, x2, y2 = map(float, line.split())
        out.append("%.2f" % math.hypot(x1 - x2, y1 - y2))
    return "\n".join(out) + "\n"

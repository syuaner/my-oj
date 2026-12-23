import math


def norm(a, b):
    if b < 0:
        a, b = -a, -b
    if a == 0:
        return "0/1"
    g = math.gcd(abs(a), b)
    return f"{a // g}/{b // g}"


def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        if parts[0] == "DEF":
            out.append("0/1")
        elif parts[0] == "ONE":
            out.append(norm(int(parts[1]), 1))
        else:
            out.append(norm(int(parts[1]), int(parts[2])))
    return "\n".join(out) + "\n"

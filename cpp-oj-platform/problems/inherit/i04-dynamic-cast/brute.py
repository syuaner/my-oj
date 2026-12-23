import math


def solve(text):
    lines = text.strip().splitlines()
    first = lines[0].split()
    n = int(first[0])
    d = float(first[1])
    cnt = 0
    areas = []
    for i in range(1, n + 1):
        parts = lines[i].split()
        k = parts[0]
        if k == "C":
            cnt += 1
            r = float(parts[1]) + d
            areas.append(math.pi * r * r)
        elif k == "R":
            w, h = float(parts[1]), float(parts[2])
            areas.append(w * h)
    out = [str(cnt)]
    for a in areas:
        out.append(f"{a:.6f}")
    out.append(f"{sum(areas):.6f}")
    return "\n".join(out) + "\n"

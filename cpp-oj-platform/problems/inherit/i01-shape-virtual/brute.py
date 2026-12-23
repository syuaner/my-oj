import math


def solve(text):
    lines = text.strip().splitlines()
    n = int(lines[0])
    out = []
    total = 0.0
    for i in range(1, n + 1):
        parts = lines[i].split()
        k = parts[0]
        if k == "C":
            r = float(parts[1])
            a = math.pi * r * r
            out.append(f"Circle {a:.6f}")
        elif k == "R":
            w, h = float(parts[1]), float(parts[2])
            a = w * h
            out.append(f"Rect {a:.6f}")
        else:
            x, y, z = float(parts[1]), float(parts[2]), float(parts[3])
            s = (x + y + z) / 2.0
            a = math.sqrt(s * (s - x) * (s - y) * (s - z))
            out.append(f"Triangle {a:.6f}")
        total += a
    out.append(f"{total:.6f}")
    return "\n".join(out) + "\n"

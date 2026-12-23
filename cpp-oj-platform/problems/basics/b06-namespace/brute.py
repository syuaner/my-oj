PI = 3.14159265358979323846


def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "C":
            r = float(parts[1])
            out.append(f"{PI * r * r:.8f}")
        elif cmd == "S":
            a = float(parts[1])
            out.append(f"{a * a:.8f}")
        else:
            x, lo, hi = float(parts[1]), float(parts[2]), float(parts[3])
            val = lo if x < lo else (hi if x > hi else x)
            out.append(f"{val:.8f}")
    return "\n".join(out) + "\n"

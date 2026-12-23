def solve(text):
    lines = text.strip().splitlines()
    t = int(lines[0])
    out = []
    for i in range(1, t + 1):
        w, h, f = map(float, lines[i].split())
        out.append(f"{w * h:.6f} {2 * (w + h):.6f} {(w * f) * (h * f):.6f} {2 * (w * f + h * f):.6f}")
    return "\n".join(out) + "\n"

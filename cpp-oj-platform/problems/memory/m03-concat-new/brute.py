def solve(text):
    lines = text.splitlines()
    t = int(lines[0])
    out = []
    for i in range(t):
        a = lines[1 + 2 * i]
        b = lines[2 + 2 * i]
        out.append(f"[{a}{b}]")
    return "\n".join(out) + "\n"

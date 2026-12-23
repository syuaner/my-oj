def solve(text):
    f = [0] * 40
    f[1] = 2
    for i in range(2, 36):
        f[i] = 3 * f[i - 1] + 2
    out = []
    for line in text.strip().split("\n"):
        out.append(str(f[int(line)]))
    return "\n".join(out) + "\n"

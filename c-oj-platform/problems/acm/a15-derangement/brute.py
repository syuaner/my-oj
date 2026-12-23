def solve(text):
    d = [0] * 25
    d[1] = 0
    d[2] = 1
    for i in range(3, 21):
        d[i] = (i - 1) * (d[i - 1] + d[i - 2])
    out = []
    for line in text.strip().split("\n"):
        out.append(str(d[int(line)]))
    return "\n".join(out) + "\n"

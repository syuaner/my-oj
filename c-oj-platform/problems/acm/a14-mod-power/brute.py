def solve(text):
    out = []
    for line in text.strip().split("\n"):
        a, b = map(int, line.split())
        if a == 0 and b == 0:
            break
        out.append(str(pow(a, b, 1000)))
    return "\n".join(out) + "\n"

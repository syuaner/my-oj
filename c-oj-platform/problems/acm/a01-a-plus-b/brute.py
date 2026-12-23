def solve(text):
    out = []
    for line in text.strip().split("\n"):
        a, b = map(int, line.split())
        out.append(str(a + b))
    return "\n".join(out) + "\n"

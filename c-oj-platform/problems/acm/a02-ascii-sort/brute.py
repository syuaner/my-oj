def solve(text):
    out = []
    for line in text.strip().split("\n"):
        chars = sorted(line.split())
        out.append(" ".join(chars))
    return "\n".join(out) + "\n"

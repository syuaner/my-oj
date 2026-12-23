def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    words = sorted(lines[1:1 + n])
    return "\n".join(words) + "\n"

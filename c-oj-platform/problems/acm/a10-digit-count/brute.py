def solve(text):
    out = []
    for line in text.split("\n"):
        if line == "":
            continue
        out.append(str(sum(ch.isdigit() and ch.isascii() for ch in line)))
    return "\n".join(out) + "\n"

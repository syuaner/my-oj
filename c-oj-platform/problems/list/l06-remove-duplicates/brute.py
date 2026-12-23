def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = list(map(int, lines[1].split()))[:n]
    out = []
    for v in vals:
        if not out or out[-1] != v:
            out.append(v)
    return " ".join(map(str, out)) + "\n"

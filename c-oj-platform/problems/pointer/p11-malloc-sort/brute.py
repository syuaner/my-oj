def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = sorted(map(int, lines[1].split()))[:n]
    return " ".join(map(str, vals)) + "\n"

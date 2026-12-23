def solve(text):
    lines = text.strip().split("\n")
    n, m = map(int, lines[0].split())
    a = list(map(int, lines[1].split()))[:n]
    b = list(map(int, lines[2].split()))[:m]
    merged = sorted(a + b)
    return " ".join(map(str, merged)) + "\n"

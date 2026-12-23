def solve(text):
    parts = text.split()
    n = int(parts[0])
    arr = sorted(int(x) for x in parts[1 : 1 + n])
    return " ".join(map(str, arr)) + "\n"

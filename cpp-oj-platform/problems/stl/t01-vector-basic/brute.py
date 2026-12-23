def solve(text):
    lines = text.strip().splitlines()
    arr = sorted(set(map(int, lines[1].split())))
    s = set(arr)
    queries = list(map(int, lines[2].split()))
    out = [str(len(arr)), " ".join(map(str, arr))]
    for x in queries:
        out.append("YES" if x in s else "NO")
    return "\n".join(out) + "\n"

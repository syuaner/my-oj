def solve(text):
    lines = text.strip().split("\n")
    n, m = map(int, lines[0].split())
    mat = [list(map(int, lines[i + 1].split())) for i in range(n)]
    out = []
    for j in range(m):
        out.append(" ".join(str(mat[i][j]) for i in range(n)))
    return "\n".join(out) + "\n"

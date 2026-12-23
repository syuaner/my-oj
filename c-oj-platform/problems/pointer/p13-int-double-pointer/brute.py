def solve(text):
    lines = text.strip().split("\n")
    n, m = map(int, lines[0].split())
    mat = [list(map(int, lines[i + 1].split())) for i in range(n)]
    row = [sum(r) for r in mat]
    col = [sum(mat[i][j] for i in range(n)) for j in range(m)]
    return " ".join(map(str, row)) + "\n" + " ".join(map(str, col)) + "\n"

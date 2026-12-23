def solve(text):
    lines = text.strip().splitlines()
    r, c = map(int, lines[0].split())
    mat = [list(map(int, lines[i + 1].split())) for i in range(r)]
    row = [sum(x) for x in mat]
    col = [sum(mat[i][j] for i in range(r)) for j in range(c)]
    out = [" ".join(map(str, row)), " ".join(map(str, col))]
    for j in range(c):
        out.append(" ".join(str(mat[i][j]) for i in range(r)))
    return "\n".join(out) + "\n"

def solve(text):
    out = []
    for line in text.strip().split("\n"):
        n = int(line)
        rows = [[1]]
        for i in range(1, n):
            prev = rows[-1]
            cur = [1]
            for j in range(1, i):
                cur.append(prev[j - 1] + prev[j])
            cur.append(1)
            rows.append(cur)
        for row in rows:
            out.append(" ".join(map(str, row)))
    return "\n".join(out) + "\n"

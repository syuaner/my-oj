def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    table = {}
    for i in range(1, n + 1):
        sid, name = lines[i].split()
        table[int(sid)] = name
    q = int(lines[n + 1])
    out = []
    for i in range(q):
        sid = int(lines[n + 2 + i])
        out.append(table.get(sid, "NOT FOUND"))
    return "\n".join(out) + "\n"

def solve(text):
    lines = text.strip().splitlines()
    n, q, root_id = map(int, lines[0].split())
    parent = [-1] * n
    ids = [0] * n
    ids[0] = root_id
    for i in range(1, n):
        p, cid = map(int, lines[i].split())
        parent[i] = p
        ids[i] = cid
    out = []
    for line in lines[n:n + q]:
        op, sidx = line.split()
        idx = int(sidx)
        if op == "D":
            d = 0
            cur = idx
            while parent[cur] != -1:
                d += 1
                cur = parent[cur]
            out.append(str(d))
        else:
            path = []
            cur = idx
            while cur != -1:
                path.append(str(ids[cur]))
                cur = parent[cur]
            out.append(" ".join(path))
    return "\n".join(out) + ("\n" if out else "")

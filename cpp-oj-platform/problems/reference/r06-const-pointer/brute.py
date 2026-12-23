def solve(text):
    lines = text.strip().splitlines()
    n, q = map(int, lines[0].split())
    a = list(map(int, lines[1].split()))
    out = []
    for i in range(2, 2 + q):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "SUM":
            l, r = int(parts[1]), int(parts[2])
            out.append(str(sum(a[l:r])))
        elif cmd == "FILL":
            l, length, v = int(parts[1]), int(parts[2]), int(parts[3])
            for j in range(l, l + length):
                a[j] = v
        elif cmd == "FIND":
            s, ch = parts[1], parts[2]
            out.append(str(s.find(ch)))
    return "\n".join(out) + "\n"

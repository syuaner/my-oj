def solve(text):
    lines = text.strip().splitlines()
    n, q = map(int, lines[0].split())
    a = list(map(int, lines[1].split()))
    for i in range(2, 2 + q):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "ADD":
            idx, v = int(parts[1]), int(parts[2])
            if idx < 0 or idx >= n:
                idx = 0
            a[idx] += v
        elif cmd == "SET":
            idx, v = int(parts[1]), int(parts[2])
            if idx < 0 or idx >= n:
                idx = 0
            a[idx] = v
        elif cmd == "ZERO":
            m = max(a)
            a[a.index(m)] = 0
        elif cmd == "INCMAX":
            v = int(parts[1])
            m = max(a)
            a[a.index(m)] += v
    return " ".join(map(str, a)) + "\n"

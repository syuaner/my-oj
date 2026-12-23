def solve(text):
    lines = text.strip().splitlines()
    n, k = map(int, lines[0].split())
    stu = []
    for i in range(1, n + 1):
        name, c, m, e = lines[i].split()
        c, m, e = int(c), int(m), int(e)
        stu.append((name, c + m + e, m))
    stu.sort(key=lambda x: (-x[1], -x[2], x[0]))
    return "\n".join(f"{name} {tot}" for name, tot, _ in stu[:k]) + "\n"

def solve(text):
    out = []
    for line in text.strip().split("\n"):
        m, n = map(int, line.split())
        if m > n:
            m, n = n, m
        even = sum(i * i for i in range(m, n + 1) if i % 2 == 0)
        odd = sum(i ** 3 for i in range(m, n + 1) if i % 2 == 1)
        out.append("%d %d" % (even, odd))
    return "\n".join(out) + "\n"

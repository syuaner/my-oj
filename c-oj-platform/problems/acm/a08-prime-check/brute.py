def is_prime(v):
    if v < 2:
        return False
    d = 2
    while d * d <= v:
        if v % d == 0:
            return False
        d += 1
    return True


def solve(text):
    out = []
    for line in text.strip().split("\n"):
        x, y = map(int, line.split())
        ok = all(is_prime(n * n + n + 41) for n in range(x, y + 1))
        out.append("OK" if ok else "Sorry")
    return "\n".join(out) + "\n"

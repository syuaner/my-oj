def solve(text):
    tokens = text.split()
    pos = 0
    T = int(tokens[pos]); pos += 1
    out = []
    for _ in range(T):
        n = int(tokens[pos]); pos += 1
        counts = {}
        for _ in range(n):
            v = int(tokens[pos]); pos += 1
            counts[v] = counts.get(v, 0) + 1
        ordered = sorted(counts, key=lambda v: (-counts[v], v))
        out.append(" ".join(map(str, ordered)))
    return "\n".join(out) + "\n"

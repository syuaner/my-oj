def solve(text):
    tokens = text.split()
    pos = 0
    T = int(tokens[pos]); pos += 1
    out = []
    for tc in range(1, T + 1):
        n = int(tokens[pos]); pos += 1
        vals = [int(x) for x in tokens[pos:pos + n]]
        pos += n
        best = None
        best_l = best_r = 0
        cur = 0
        start = 1
        for i, x in enumerate(vals, 1):
            if cur < 0:
                cur = x
                start = i
            else:
                cur += x
            if best is None or cur > best:
                best = cur
                best_l, best_r = start, i
        out.append("Case %d: %d %d %d" % (tc, best, best_l, best_r))
    return "\n".join(out) + "\n"

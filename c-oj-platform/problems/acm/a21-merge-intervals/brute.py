def solve(text):
    tokens = text.split()
    pos = 0
    T = int(tokens[pos]); pos += 1
    out = []
    for tc in range(1, T + 1):
        n = int(tokens[pos]); pos += 1
        intervals = []
        for _ in range(n):
            l, r = int(tokens[pos]), int(tokens[pos + 1]); pos += 2
            intervals.append((l, r))
        intervals.sort()
        count = total = 0
        cur_l, cur_r = intervals[0]
        for l, r in intervals[1:]:
            if l <= cur_r:
                cur_r = max(cur_r, r)
            else:
                count += 1
                total += cur_r - cur_l
                cur_l, cur_r = l, r
        count += 1
        total += cur_r - cur_l
        out.append("Case %d: %d %d" % (tc, count, total))
    return "\n".join(out) + "\n"

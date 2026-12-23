def solve(text):
    tokens = text.split()
    pos = 0
    out = []
    while pos < len(tokens):
        n = int(tokens[pos]); pos += 1
        if n == 0:
            break
        neg = zero = pos_count = 0
        for _ in range(n):
            x = int(tokens[pos]); pos += 1
            if x < 0:
                neg += 1
            elif x == 0:
                zero += 1
            else:
                pos_count += 1
        out.append("%d %d %d" % (neg, zero, pos_count))
    return "\n".join(out) + "\n"

def solve(text):
    tokens = text.split()
    pos = 0
    out = []
    while pos < len(tokens):
        n = int(tokens[pos]); pos += 1
        if n == 0:
            break
        vals = [int(x) for x in tokens[pos:pos + n]]
        pos += n
        vals.sort(key=lambda x: (-abs(x), -x))
        out.append(" ".join(map(str, vals)))
    return "\n".join(out) + "\n"

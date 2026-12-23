def solve(text):
    tokens = text.split()
    pos = 0
    out = []
    while pos < len(tokens):
        n = int(tokens[pos]); pos += 1
        product = 1
        for _ in range(n):
            x = int(tokens[pos]); pos += 1
            if x % 2 != 0:
                product *= x
        out.append(str(product))
    return "\n".join(out) + "\n"

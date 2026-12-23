def eval_tokens(tokens, idx):
    tok = tokens[idx]
    if tok == "+":
        lv, idx = eval_tokens(tokens, idx + 1)
        rv, idx = eval_tokens(tokens, idx)
        return lv + rv, idx
    if tok == "*":
        lv, idx = eval_tokens(tokens, idx + 1)
        rv, idx = eval_tokens(tokens, idx)
        return lv * rv, idx
    if tok == "~":
        v, idx = eval_tokens(tokens, idx + 1)
        return -v, idx
    return int(tok), idx + 1


def solve(text):
    lines = text.strip().splitlines()
    t = int(lines[0])
    out = []
    for i in range(1, t + 1):
        tokens = lines[i].split()
        val, _ = eval_tokens(tokens, 0)
        out.append(str(val))
    return "\n".join(out) + "\n"

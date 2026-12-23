def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    lst = []
    out = []
    for line in lines[1:q + 1]:
        parts = line.split()
        op = parts[0]
        if op == "PUSH":
            lst.insert(0, int(parts[1]))
        elif op == "POP":
            if lst:
                lst.pop(0)
        elif op == "REV":
            lst.reverse()
        elif op == "DUMP":
            if not lst:
                out.append("EMPTY")
            else:
                out.append(" ".join(map(str, lst)))
    return "\n".join(out) + ("\n" if out else "")

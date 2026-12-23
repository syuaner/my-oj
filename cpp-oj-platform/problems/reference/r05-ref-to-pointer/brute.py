def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    stack = []
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "PUSH":
            stack.append(int(parts[1]))
        elif cmd == "POP":
            if stack:
                stack.pop()
        elif cmd == "PRINT":
            if not stack:
                out.append("EMPTY")
            else:
                out.append(" ".join(map(str, reversed(stack))))
    return "\n".join(out) + "\n"

def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    buf = []
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "S":
            buf.append(parts[1])
        elif cmd == "I":
            buf.append(str(int(parts[1])))
        elif cmd == "CHAIN":
            buf.append(parts[1] + str(int(parts[2])) + parts[3])
        elif cmd == "SHOW":
            out.append("[" + "".join(buf) + "]")
        elif cmd == "CLEAR":
            buf.clear()
    return "\n".join(out) + ("\n" if out else "")

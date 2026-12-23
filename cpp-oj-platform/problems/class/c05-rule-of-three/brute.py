def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    slots = [None] * 8
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "MAKE":
            slots[int(parts[1])] = [0] * int(parts[2])
        elif cmd == "COPY":
            slots[int(parts[1])] = list(slots[int(parts[2])])
        elif cmd == "ASSIGN":
            slots[int(parts[1])] = list(slots[int(parts[2])])
        elif cmd == "SET":
            slots[int(parts[1])][int(parts[2])] = int(parts[3])
        elif cmd == "GET":
            out.append(str(slots[int(parts[1])][int(parts[2])]))
        elif cmd == "SIZE":
            out.append(str(len(slots[int(parts[1])])))
        elif cmd == "DUMP":
            arr = slots[int(parts[1])]
            out.append(" ".join(map(str, arr)) if arr else "EMPTY")
    return "\n".join(out) + ("\n" if out else "")

def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    slots = [""] * 8
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "DEF":
            slots[int(parts[1])] = ""
        elif cmd == "SET":
            slots[int(parts[1])] = "" if parts[2] == "-" else parts[2]
        elif cmd == "COPY":
            slots[int(parts[1])] = slots[int(parts[2])]
        elif cmd == "ASSIGN":
            slots[int(parts[1])] = slots[int(parts[2])]
        elif cmd == "ADD":
            slots[int(parts[1])] = slots[int(parts[2])] + slots[int(parts[3])]
        elif cmd == "MOD":
            idx = int(parts[2])
            s = slots[int(parts[1])]
            slots[int(parts[1])] = s[:idx] + parts[3] + s[idx + 1 :]
        elif cmd == "EQ":
            out.append("1" if slots[int(parts[1])] == slots[int(parts[2])] else "0")
        elif cmd == "SHOW":
            s = slots[int(parts[1])]
            out.append(f"{len(s)} [{s}]")
    return "\n".join(out) + ("\n" if out else "")

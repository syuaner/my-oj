def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    arr = []
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "INS":
            pos, val = int(parts[1]), int(parts[2])
            if pos <= 0:
                arr.insert(0, val)
            elif pos >= len(arr):
                arr.append(val)
            else:
                arr.insert(pos, val)
        elif cmd == "DEL":
            pos = int(parts[1])
            if 0 <= pos < len(arr):
                arr.pop(pos)
        elif cmd == "FIND":
            val = int(parts[1])
            try:
                out.append(str(arr.index(val)))
            except ValueError:
                out.append("-1")
        elif cmd == "PRINT":
            out.append(" ".join(map(str, arr)) if arr else "EMPTY")
        elif cmd == "CLEAR":
            arr.clear()
    return "\n".join(out) + ("\n" if out else "")

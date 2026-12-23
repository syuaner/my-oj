def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    arr = []
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "PUSH":
            arr.append(int(parts[1]))
        elif cmd == "POP":
            if arr:
                arr.pop()
        elif cmd == "GET":
            out.append(str(arr[int(parts[1])]))
        elif cmd == "SIZE":
            out.append(str(len(arr)))
    return "\n".join(out) + ("\n" if out else "")

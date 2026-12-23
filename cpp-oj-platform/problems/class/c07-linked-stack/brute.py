def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    st = []
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "PUSH":
            st.append(int(parts[1]))
        elif cmd == "POP":
            if st:
                st.pop()
        elif cmd == "TOP":
            out.append(str(st[-1]))
        elif cmd == "SIZE":
            out.append(str(len(st)))
        elif cmd == "EMPTY":
            out.append("1" if not st else "0")
    return "\n".join(out) + ("\n" if out else "")

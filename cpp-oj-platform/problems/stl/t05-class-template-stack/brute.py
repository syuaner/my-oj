def sim(ops):
    st = []
    out = []
    for line in ops:
        parts = line.split()
        op = parts[0]
        if op == "PUSH":
            st.append(parts[1])
        elif op == "POP":
            if not st:
                out.append("error")
            else:
                st.pop()
        elif op == "TOP":
            if not st:
                out.append("error")
            else:
                out.append(st[-1])
        elif op == "SIZE":
            out.append(str(len(st)))
        elif op == "EMPTY":
            out.append("true" if not st else "false")
    return out


def solve(text):
    lines = text.strip().splitlines()
    q1 = int(lines[0])
    ops1 = lines[1:1 + q1]
    q2 = int(lines[1 + q1])
    ops2 = lines[2 + q1:2 + q1 + q2]
    return "\n".join(sim(ops1) + sim(ops2)) + "\n"

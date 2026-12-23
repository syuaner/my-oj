def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    queues = [[], []]
    out = []
    for line in lines[1:q + 1]:
        parts = line.split()
        op = parts[0]
        if op == "ADD":
            idx = int(parts[1])
            tid = int(parts[2])
            name = parts[3]
            queues[idx].append((tid, name))
        elif op == "MOVE":
            frm, to = int(parts[1]), int(parts[2])
            if queues[frm] and frm != to:
                queues[to].append(queues[frm].pop())
        elif op == "DROP":
            idx = int(parts[1])
            if queues[idx]:
                queues[idx].pop()
        elif op == "SHOW":
            idx = int(parts[1])
            if not queues[idx]:
                out.append("EMPTY")
            else:
                out.append(" ".join(f"{tid}:{name}" for tid, name in queues[idx]))
    return "\n".join(out) + ("\n" if out else "")

def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    alive = 0
    created = 0
    pool = {}
    next_id = 0
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "NEW":
            pool[next_id] = True
            next_id += 1
            alive += 1
            created += 1
        elif cmd == "COPY":
            pool[next_id] = True
            next_id += 1
            alive += 1
            created += 1
        elif cmd == "DEL":
            idx = int(parts[1])
            if pool.get(idx):
                pool[idx] = False
                alive -= 1
        elif cmd == "SCOPE":
            alive += 3
            created += 3
            out.append(f"{alive} {created}")
            alive -= 3
        elif cmd == "STAT":
            out.append(f"{alive} {created}")
    return "\n".join(out) + ("\n" if out else "")

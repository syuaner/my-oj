def solve(text):
    lines = text.strip().splitlines()
    m, q = map(int, lines[0].split())
    slots = [None] * m  # 每个槽位存对象 id 或 None
    values = {}
    counts = {}
    next_oid = 1
    out = []

    def dec(oid):
        if oid is None:
            return
        counts[oid] -= 1
        if counts[oid] == 0:
            del counts[oid]
            del values[oid]

    for line in lines[1:q + 1]:
        parts = line.split()
        op = parts[0]
        if op == "CREATE":
            i, v = int(parts[1]), int(parts[2])
            dec(slots[i])
            oid = next_oid
            next_oid += 1
            values[oid] = v
            counts[oid] = 1
            slots[i] = oid
        elif op == "COPY":
            dst, src = int(parts[1]), int(parts[2])
            if dst != src:
                oid = slots[src]
                if oid is not None:
                    counts[oid] += 1
                dec(slots[dst])
                slots[dst] = oid
        elif op == "RESET":
            i = int(parts[1])
            dec(slots[i])
            slots[i] = None
        elif op == "COUNT":
            i = int(parts[1])
            oid = slots[i]
            out.append(str(counts[oid] if oid is not None else 0))
        elif op == "VAL":
            i = int(parts[1])
            oid = slots[i]
            out.append(str(values[oid]) if oid is not None else "NULL")

    return "\n".join(out) + ("\n" if out else "")

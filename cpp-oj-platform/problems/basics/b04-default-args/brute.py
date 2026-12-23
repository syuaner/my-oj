def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        cmd = parts[0]
        if cmd == "P1":
            b = int(parts[1])
            out.append(str(b * b))
        elif cmd == "P2":
            b, e = int(parts[1]), int(parts[2])
            out.append(str(1 if e == 0 else b ** e))
        elif cmd == "R1":
            out.append(f"[{parts[1] * 2}]")
        elif cmd == "R2":
            s, t = parts[1], int(parts[2])
            out.append(f"[{s * max(0, t)}]")
        elif cmd == "R3":
            s, t, sep = parts[1], int(parts[2]), parts[3]
            out.append(f"[{sep.join([s] * t) if t > 0 else ''}]")
    return "\n".join(out) + "\n"

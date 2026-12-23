def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    out = []
    for i in range(1, q + 1):
        parts = lines[i].split()
        tag = parts[0]
        if tag == "I":
            out.append(str(max(int(parts[1]), int(parts[2]))))
        elif tag == "D":
            out.append(f"{max(float(parts[1]), float(parts[2])):.2f}")
        else:
            out.append(max(parts[1], parts[2]))
    return "\n".join(out) + "\n"

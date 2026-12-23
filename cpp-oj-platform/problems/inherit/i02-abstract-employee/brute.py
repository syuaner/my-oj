def solve(text):
    lines = text.strip().splitlines()
    n = int(lines[0])
    items = []
    for i in range(1, n + 1):
        parts = lines[i].split()
        k, name = parts[0], parts[1]
        if k == "M":
            sal = float(parts[2]) + float(parts[3])
        elif k == "E":
            sal = float(parts[2]) * float(parts[3])
        else:
            sal = float(parts[2])
        items.append((name, sal))
    items.sort(key=lambda x: (-round(x[1], 9), x[0]))
    return "\n".join(f"{nm} {sal:.2f}" for nm, sal in items) + "\n"

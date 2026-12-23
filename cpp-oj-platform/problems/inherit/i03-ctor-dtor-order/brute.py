def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    out = []
    ctor_d = ["Base ctor", "Member ctor", "Derived ctor"]
    dtor_d = ["Derived dtor", "Member dtor", "Base dtor"]
    for i in range(1, q + 1):
        parts = lines[i].split()
        op = parts[0]
        if op in ("STACK", "HEAP"):
            out.extend(ctor_d)
            out.extend(dtor_d)
        elif op == "BASE":
            out.append("Base ctor")
            out.append("Base dtor")
        elif op == "BATCH":
            k = int(parts[1])
            for _ in range(k):
                out.extend(ctor_d)
            for _ in range(k):
                out.extend(dtor_d)
    return "\n".join(out) + "\n"

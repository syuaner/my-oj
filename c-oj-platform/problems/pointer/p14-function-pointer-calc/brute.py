def cdiv(a, b):
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def cmod(a, b):
    return a - cdiv(a, b) * b


def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    out = []
    for i in range(1, n + 1):
        a, op, b = lines[i].split()
        a, b = int(a), int(b)
        if op == "+":
            v = a + b
        elif op == "-":
            v = a - b
        elif op == "*":
            v = a * b
        elif op == "/":
            v = cdiv(a, b)
        else:
            v = cmod(a, b)
        out.append(str(v))
    return "\n".join(out) + "\n"

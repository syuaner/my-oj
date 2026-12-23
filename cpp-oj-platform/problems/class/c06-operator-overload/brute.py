from fractions import Fraction


def parse(s):
    a, b = s.split("/")
    return Fraction(int(a), int(b))


def fmt(f):
    return f"{f.numerator}/{f.denominator}"


def solve(text):
    lines = text.strip().splitlines()
    q = int(lines[0])
    out = []
    for i in range(1, q + 1):
        s1, op, s2 = lines[i].split()
        a, b = parse(s1), parse(s2)
        if op == "+":
            out.append(fmt(a + b))
        elif op == "-":
            out.append(fmt(a - b))
        elif op == "*":
            out.append(fmt(a * b))
        elif op == "/":
            out.append(fmt(a / b))
        elif op == "==":
            out.append("1" if a == b else "0")
        elif op == "<":
            out.append("1" if a < b else "0")
    return "\n".join(out) + "\n"

def solve(text):
    a, b, c, d, op = text.split()
    a, b, c, d = int(a), int(b), int(c), int(d)
    if op == "+":
        re, im = a + c, b + d
    elif op == "-":
        re, im = a - c, b - d
    else:
        re, im = a * c - b * d, a * d + b * c
    if im == 0:
        return "%d\n" % re
    return "%d%s%di\n" % (re, "+" if im > 0 else "-", abs(im))

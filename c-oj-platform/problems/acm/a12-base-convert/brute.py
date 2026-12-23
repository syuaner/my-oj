def convert(n, r):
    digits = "0123456789ABCDEF"
    if n == 0:
        return "0"
    sign = "-" if n < 0 else ""
    n = abs(n)
    out = []
    while n:
        out.append(digits[n % r])
        n //= r
    return sign + "".join(reversed(out))


def solve(text):
    out = []
    for line in text.strip().split("\n"):
        n, r = map(int, line.split())
        out.append(convert(n, r))
    return "\n".join(out) + "\n"

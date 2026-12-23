import random


def generate():
    rng = random.Random(214)
    cases = []

    def expr(a, op, b):
        return "%d %s %d" % (a, op, b)

    def block(lines):
        return "%d\n%s\n" % (len(lines), "\n".join(lines))

    cases.append(("样例", "2\n7 + 5\n-7 / 2\n"))
    cases.append(("零与单位", "4\n0 + 0\n5 * 1\n0 - 9\n8 / 1\n"))
    cases.append(("负数除法与取模", "6\n-7 / 2\n7 / -2\n-7 % 2\n7 % -2\n-7 % -2\n-9 / 4\n"))
    small = [expr(rng.randint(-100, 100), rng.choice("+-*"), rng.randint(-100, 100)) for _ in range(20)]
    cases.append(("小随机加减乘", block(small)))
    divs = [expr(rng.randint(-1000, 1000), rng.choice("/%"), rng.choice([-7, -3, -1, 1, 2, 5, 9, 13]))
            for _ in range(20)]
    cases.append(("除法与取模", block(divs)))
    for _ in range(3):
        lines = []
        for _ in range(200):
            op = rng.choice("+-*/%")
            a = rng.randint(-10 ** 9, 10 ** 9)
            b = rng.randint(-10 ** 9, 10 ** 9)
            if op in "/%" and b == 0:
                b = 1
            lines.append(expr(a, op, b))
        cases.append(("随机 200 条", block(lines)))
    cases.append(("含边界值", block([
        expr(10 ** 9, "*", 10 ** 9), expr(-10 ** 9, "*", 10 ** 9),
        expr(10 ** 9, "-", -10 ** 9), expr(10 ** 9, "%", 7),
    ])))
    lines = []
    for _ in range(1000):
        op = rng.choice("+-*/%")
        a = rng.randint(-10 ** 9, 10 ** 9)
        b = rng.randint(1, 1000) if op in "/%" else rng.randint(-10 ** 9, 10 ** 9)
        lines.append(expr(a, op, b))
    cases.append(("n=1000", block(lines)))
    return cases

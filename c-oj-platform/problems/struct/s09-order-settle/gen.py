import random


def order_lines(rng, oid, m, max_price=1000):
    total = 0
    lines = ["%d %d" % (oid, m)]
    for _ in range(m):
        price = rng.randint(1, max_price)
        qty = rng.randint(1, 100)
        name = "".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(rng.randint(3, 10)))
        lines.append("%s %d %d" % (name, price, qty))
    return lines


def build(rng, n, min_items=1, max_items=8):
    lines = [str(n)]
    for oid in range(1, n + 1):
        m = rng.randint(min_items, max_items)
        lines.extend(order_lines(rng, oid, m))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(109)
    cases = []
    cases.append(("样例", "2\n1 2\napple 100 3\npen 20 2\n2 1\nbook 600 1\n"))
    cases.append(("小额订单", "1\n1 1\npen 10 1\n"))
    cases.append(("恰好 200 与恰好 500", "2\n1 2\na 100 1\nb 100 1\n2 1\nc 500 1\n"))
    for _ in range(3):
        cases.append(("随机订单", build(rng, rng.randint(3, 20), 1, 4)))
    for _ in range(2):
        cases.append(("中等规模", build(rng, 200, 1, 8)))
    cases.append(("最大规模 / 每单 50 件", build(rng, 1000, 50, 50)))
    cases.append(("金额并列", "3\n8 1\na 300 1\n2 1\nb 300 1\n5 1\nc 100 3\n"))
    return cases

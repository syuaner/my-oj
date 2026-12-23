def solve(text):
    tokens = text.split()
    pos = 0
    n = int(tokens[pos]); pos += 1
    orders = []
    for _ in range(n):
        oid = int(tokens[pos]); m = int(tokens[pos + 1]); pos += 2
        total = 0
        for _ in range(m):
            pos += 1  # name
            price = int(tokens[pos]); qty = int(tokens[pos + 1]); pos += 2
            total += price * qty
        if total >= 500:
            cut = 50
        elif total >= 200:
            cut = 20
        else:
            cut = 0
        orders.append((total - cut, oid))
    orders.sort(key=lambda x: (-x[0], x[1]))
    return "".join("%d %d\n" % (oid, pay) for pay, oid in orders)

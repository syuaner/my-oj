def solve(text):
    lines = text.strip().split("\n")
    n, head = map(int, lines[0].split())
    nxt = {}
    for i in range(1, n + 1):
        a, b = map(int, lines[i].split())
        nxt[a] = b
    order = []
    cur = head
    while cur:
        order.append(str(cur))
        cur = nxt[cur]
    return " ".join(order) + "\n"

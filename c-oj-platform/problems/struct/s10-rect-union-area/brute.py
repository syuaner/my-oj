def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    rects = []
    xs, ys = set(), set()
    for i in range(1, n + 1):
        x1, y1, x2, y2 = map(int, lines[i].split())
        rects.append((x1, y1, x2, y2))
        xs.update((x1, x2))
        ys.update((y1, y2))
    xs, ys = sorted(xs), sorted(ys)
    area = 0
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cx, cy = xs[i], ys[j]
            if any(x1 <= cx < x2 and y1 <= cy < y2 for x1, y1, x2, y2 in rects):
                area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
    return "%d\n" % area

def solve(text):
    lines = text.strip().split("\n")
    n, q = map(int, lines[0].split())
    cur = list(map(int, lines[1].split()))[:n]
    answers = []
    for i in range(q):
        parts = lines[2 + i].split()
        if parts[0] == "L":
            x, y = int(parts[1]), int(parts[2])
            cur.insert(cur.index(x), y)
        elif parts[0] == "R":
            x, y = int(parts[1]), int(parts[2])
            cur.insert(cur.index(x) + 1, y)
        elif parts[0] == "D":
            cur.remove(int(parts[1]))
        else:
            answers.append(str(cur[int(parts[1]) - 1]))
    return ("\n".join(answers) + "\n" + " ".join(map(str, cur)) + "\n"
            + " ".join(map(str, reversed(cur))) + "\n")

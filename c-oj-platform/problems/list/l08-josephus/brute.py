def solve(text):
    n, k = map(int, text.split())
    people = list(range(1, n + 1))
    idx = 0
    out = []
    while people:
        idx = (idx + k - 1) % len(people)
        out.append(str(people.pop(idx)))
    return " ".join(out) + "\n"

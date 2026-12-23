from collections import Counter


def solve(text):
    tokens = text.split()
    k = int(tokens[0])
    cnt = Counter(tokens[1:])
    items = sorted(cnt.items(), key=lambda x: (-x[1], x[0]))
    return "\n".join(f"{w} {c}" for w, c in items[:k]) + "\n"

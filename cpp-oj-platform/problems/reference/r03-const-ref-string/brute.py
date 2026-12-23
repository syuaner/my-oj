VOWELS = set("aeiouAEIOU")


def solve(text):
    lines = text.splitlines()
    t = int(lines[0])
    out = []
    for i in range(1, t + 1):
        s = lines[i]
        cnt = sum(1 for ch in s if ch in VOWELS)
        out.append(str(cnt))
        out.append(s.upper())
    return "\n".join(out) + "\n"

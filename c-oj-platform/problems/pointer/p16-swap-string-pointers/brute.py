def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    words = list(lines[1:1 + n])
    m = int(lines[1 + n])
    for k in range(m):
        i, j = map(int, lines[2 + n + k].split())
        words[i - 1], words[j - 1] = words[j - 1], words[i - 1]
    return "\n".join(words) + "\n"

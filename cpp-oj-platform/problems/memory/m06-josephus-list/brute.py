def josephus_math(n, k):
    ans = 0
    for i in range(2, n + 1):
        ans = (ans + k) % i
    return ans + 1


def solve(text):
    lines = text.strip().splitlines()
    t = int(lines[0])
    out = []
    for i in range(1, t + 1):
        n, k = map(int, lines[i].split())
        out.append(str(josephus_math(n, k)))
    return "\n".join(out) + "\n"

def solve(text):
    out = []
    for line in text.strip().split("\n"):
        n, m = map(int, line.split())
        nums = [2 * i for i in range(1, n + 1)]
        groups = []
        for start in range(0, n, m):
            part = nums[start:start + m]
            groups.append(str(sum(part) // len(part)))
        out.append(" ".join(groups))
    return "\n".join(out) + "\n"

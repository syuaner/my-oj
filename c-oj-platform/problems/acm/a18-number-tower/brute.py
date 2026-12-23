def solve(text):
    tokens = text.split()
    pos = 0
    T = int(tokens[pos]); pos += 1
    out = []
    for _ in range(T):
        n = int(tokens[pos]); pos += 1
        rows = []
        for i in range(1, n + 1):
            rows.append([int(x) for x in tokens[pos:pos + i]])
            pos += i
        dp = rows[-1][:]
        for i in range(n - 2, -1, -1):
            for j in range(i + 1):
                dp[j] = rows[i][j] + max(dp[j], dp[j + 1])
        out.append(str(dp[0]))
    return "\n".join(out) + "\n"

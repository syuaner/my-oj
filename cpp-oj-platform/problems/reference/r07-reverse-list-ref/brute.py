def solve(text):
    nums = list(map(int, text.split()))
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        n = nums[pos]
        pos += 1
        arr = nums[pos:pos + n]
        pos += n
        if n == 0:
            out.append("NONE NONE")
            out.append("EMPTY")
        else:
            m1 = arr[n // 2]
            rev = list(reversed(arr))
            m2 = rev[n // 2]
            out.append(f"{m1} {m2}")
            out.append(" ".join(map(str, rev)))
    return "\n".join(out) + "\n"

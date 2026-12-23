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
        out.append(f"{min(arr)} {max(arr)}")
    return "\n".join(out) + "\n"

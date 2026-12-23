def solve(text):
    nums = list(map(int, text.split()))
    n, q = nums[0], nums[1]
    a = nums[2:2 + n]
    pos = 2 + n
    for _ in range(q):
        i, j = nums[pos], nums[pos + 1]
        pos += 2
        a[i], a[j] = a[j], a[i]
    return " ".join(map(str, a)) + "\n"

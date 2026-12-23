def solve(text):
    nums = list(map(int, text.split()))
    n = nums[0]
    arr = nums[1:1 + n]
    s = sum(arr)
    return f"{s} {s / n:.2f}\n"

def solve(text):
    nums = sorted(int(x) for x in text.split())
    return " ".join(map(str, nums)) + "\n"

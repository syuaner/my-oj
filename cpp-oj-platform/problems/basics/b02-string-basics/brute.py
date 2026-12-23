def solve(text):
    lines = text.splitlines()
    s = lines[0]
    sub = lines[1]
    cnt = s.count(sub)  # Python str.count is non-overlapping
    return f"{len(s)}\n{s[::-1]}\n{s.upper()}\n{cnt}\n"

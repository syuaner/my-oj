def solve(text):
    s, t = text.split()
    joined = s + t
    return "%s\n%s\n%d\n" % (s, joined, len(joined))

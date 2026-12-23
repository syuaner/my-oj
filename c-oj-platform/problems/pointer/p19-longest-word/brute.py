def solve(text):
    words = text.rstrip("\n").split(" ")
    best = words[0]
    for w in words[1:]:
        if len(w) > len(best):
            best = w
    return "%s %d\n" % (best, len(best))

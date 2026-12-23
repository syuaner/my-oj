def solve(text):
    line = text.rstrip("\n")
    words = line.split(" ")
    return "%d\n%s\n" % (len(words), "\n".join(words))

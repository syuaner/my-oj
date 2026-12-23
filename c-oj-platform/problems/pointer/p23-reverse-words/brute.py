def solve(text):
    words = text.rstrip("\n").split(" ")
    return " ".join(reversed(words)) + "\n"

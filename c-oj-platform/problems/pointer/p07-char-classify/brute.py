def solve(text):
    line = text.split("\n")[0] if "\n" in text else text
    letters = sum(c.isalpha() and c.isascii() for c in line)
    digits = sum(c.isdigit() and c.isascii() for c in line)
    spaces = line.count(" ")
    others = len(line) - letters - digits - spaces
    return "%d %d %d %d\n" % (letters, digits, spaces, others)

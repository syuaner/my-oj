import itertools


def solve(text):
    s = text.strip()
    out = []
    for ch, group in itertools.groupby(s):
        out.append("%s%d" % (ch, len(list(group))))
    return "".join(out) + "\n"

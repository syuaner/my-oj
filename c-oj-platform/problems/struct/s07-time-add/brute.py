def solve(text):
    h, m, s, k = map(int, text.split())
    total = h * 3600 + m * 60 + s + k
    days, rest = divmod(total, 86400)
    hh, rest = divmod(rest, 3600)
    mm, ss = divmod(rest, 60)
    return "%d %02d:%02d:%02d\n" % (days, hh, mm, ss)

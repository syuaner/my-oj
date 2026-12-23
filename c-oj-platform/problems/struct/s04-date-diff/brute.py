import datetime


def solve(text):
    y1, m1, d1, y2, m2, d2 = map(int, text.split())
    a = datetime.date(y1, m1, d1)
    b = datetime.date(y2, m2, d2)
    return "%d\n" % abs((a - b).days)

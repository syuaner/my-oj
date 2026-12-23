import datetime
import random


def fmt(d):
    return "%d %d %d" % (d.year, d.month, d.day)


def line(a, b):
    return fmt(a) + " " + fmt(b) + "\n"


def generate():
    rng = random.Random(104)
    cases = []
    cases.append(("样例 1（跨一年）", "2020 1 1 2020 12 31\n"))
    cases.append(("样例 2（闰年二月）", "2024 2 28 2024 3 1\n"))
    cases.append(("同一天", "2000 6 15 2000 6 15\n"))
    cases.append(("相邻两天", "1999 12 31 2000 1 1\n"))
    cases.append(("跨闰年 2 月 29 日", line(datetime.date(2024, 2, 28), datetime.date(2024, 3, 2))))
    base = datetime.date(1900, 1, 1)
    span = (datetime.date(2100, 12, 31) - base).days
    for _ in range(3):
        a = base + datetime.timedelta(days=rng.randint(0, span))
        b = base + datetime.timedelta(days=rng.randint(0, span))
        cases.append(("随机日期", line(a, b)))
    cases.append(("世纪边界", "1900 1 1 2000 2 29\n"))
    cases.append(("最大跨度", "1900 1 1 2100 12 31\n"))
    return cases

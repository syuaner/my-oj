import random


def line(n, r):
    return "%d %d\n" % (n, r)


def generate():
    rng = random.Random(412)
    cases = []
    cases.append(("样例", "10 2\n-10 16\n"))
    cases.append(("0 与 1", "0 2\n1 2\n1 16\n"))
    cases.append(("负数", "-1 8\n-255 16\n-1000000000 2\n"))
    cases.append(("二进制", "255 2\n1024 2\n"))
    cases.append(("十六进制", "3735928559 16\n-48879 16\n"))
    for _ in range(3):
        lines = []
        for _ in range(20):
            lines.append(line(rng.randint(-100000, 100000), rng.randint(2, 16)))
        cases.append(("随机 20 组", "".join(lines)))
    cases.append(("随机 500 组", "".join(
        line(rng.randint(-10 ** 9, 10 ** 9), rng.randint(2, 16)) for _ in range(500))))
    cases.append(("边界值", "1000000000 2\n-1000000000 16\n999999999 7\n"))
    return cases

import random


def generate():
    rng = random.Random(204)

    def block(n):
        vals = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
        return "%d\n%s\n" % (n, " ".join(map(str, vals)))

    cases = []
    cases.append(("样例", "5\n1 2 3 4 5\n"))
    cases.append(("n=1", "1\n42\n"))
    cases.append(("n=2", "2\n-1 1\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng.randint(3, 20))))
    for _ in range(2):
        cases.append(("中等规模随机", block(10000)))
    cases.append(("n=20000", block(20000)))
    cases.append(("n=19999（奇数）", block(19999)))
    return cases

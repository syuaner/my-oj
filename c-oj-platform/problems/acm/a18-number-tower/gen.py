import random


def triangle(rng, n, lo=0, hi=99):
    parts = [str(n)]
    for i in range(1, n + 1):
        parts.append(" ".join(str(rng.randint(lo, hi)) for _ in range(i)))
    return "\n".join(parts) + "\n"


def generate():
    rng = random.Random(418)
    cases = []
    cases.append(("样例", "1\n5\n7\n3 8\n8 1 0\n2 7 4 4\n4 5 2 6 5\n"))
    cases.append(("n = 1", "1\n1\n42\n"))
    cases.append(("n = 2", "1\n2\n9\n1 2\n"))
    parts = ["5\n"]
    for _ in range(5):
        parts.append(triangle(rng, rng.randint(3, 10)))
    cases.append(("随机 5 组", "".join(parts)))
    parts = ["10\n"]
    for _ in range(10):
        parts.append(triangle(rng, 20))
    cases.append(("T = 10、n = 20", "".join(parts)))
    cases.append(("n = 50 随机", "1\n" + triangle(rng, 50)))
    cases.append(("T = 3、n = 100", "3\n" + triangle(rng, 100) + triangle(rng, 100) + triangle(rng, 100)))
    cases.append(("n = 100 随机", "1\n" + triangle(rng, 100)))
    cases.append(("n = 100 全 99", "1\n" + triangle(rng, 100, 99, 99)))
    cases.append(("n = 100 全 0", "1\n" + triangle(rng, 100, 0, 0)))
    return cases

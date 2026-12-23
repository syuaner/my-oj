import random


def rand_name(rng, length=5):
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return "".join(rng.choice(letters) for _ in range(length))


def block(rng, n, hi=100):
    lines = [str(n)]
    for _ in range(n):
        lines.append("%s %d %d %d" % (rand_name(rng), rng.randint(0, hi),
                                      rng.randint(0, hi), rng.randint(0, hi)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(101)
    cases = []
    cases.append(("样例", "3\nAlice 90 80 70\nBob 85 90 75\nCarol 80 80 80\n"))
    cases.append(("n=1", "1\nZoe 100 99 98\n"))
    cases.append(("并列最高分", "3\nAnn 100 0 0\nBen 50 50 0\nCid 0 0 100\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng, rng.randint(2, 10))))
    for _ in range(3):
        cases.append(("中等规模随机", block(rng, rng.randint(50, 100))))
    lines = ["100"]
    for _ in range(100):
        lines.append("%s 100 100 100" % rand_name(rng))
    cases.append(("最大规模 / 全部并列", "\n".join(lines) + "\n"))
    return cases

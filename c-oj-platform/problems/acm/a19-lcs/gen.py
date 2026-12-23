import random
import string


def pair(rng, la, lb):
    a = "".join(rng.choice(string.ascii_lowercase) for _ in range(la))
    b = "".join(rng.choice(string.ascii_lowercase) for _ in range(lb))
    return a + "\n" + b + "\n"


def generate():
    rng = random.Random(419)
    cases = []
    cases.append(("样例", "abcfbc\nabfcab\nprogramming\ncontest\nabcd\nmnp\n"))
    cases.append(("单字符", "a\na\n"))
    cases.append(("相同字符串", "abcdef\nabcdef\n"))
    cases.append(("无公共字符", "abc\nxyz\n"))
    for _ in range(3):
        parts = []
        for _ in range(10):
            parts.append(pair(rng, rng.randint(1, 30), rng.randint(1, 30)))
        cases.append(("随机 10 组", "".join(parts)))
    parts = []
    for _ in range(50):
        parts.append(pair(rng, rng.randint(1, 50), rng.randint(1, 50)))
    cases.append(("50 组短串", "".join(parts)))
    cases.append(("长度 1000（相同）", "".join(["a" * 1000 + "\n"] * 2)))
    parts = [pair(rng, 1000, 1000) for _ in range(5)]
    cases.append(("5 组长度 1000", "".join(parts)))
    return cases

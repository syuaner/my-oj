import random
import string


def line(rng, max_len=40):
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{};:,.<>?"
    return "".join(rng.choice(alphabet) for _ in range(rng.randint(1, max_len))) + "\n"


def block(rng, n, max_len=40):
    return "".join(line(rng, max_len) for _ in range(n))


def generate():
    rng = random.Random(410)
    cases = []
    cases.append(("样例", "abc123\n"))
    cases.append(("无数字", "abcdef\n!@#$\n"))
    cases.append(("全数字", "1234567890\n0000\n"))
    cases.append(("标点混合", "a1!b2?c3\nx9-y8_z7\n"))
    for _ in range(3):
        cases.append(("随机 100 行", block(rng, 100)))
    cases.append(("500 行", block(rng, 500)))
    cases.append(("1000 行", block(rng, 1000)))
    cases.append(("1000 字符的长行", (("ab12" * 250) + "\n")))
    return cases

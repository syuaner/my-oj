import random
import string


def random_line(rng, n):
    alphabet = string.ascii_letters + string.digits + " " * 4 + ".,!?;:-_()[]{}"
    return "".join(rng.choice(alphabet) for _ in range(n)) + "\n"


def generate():
    rng = random.Random(207)
    cases = []
    cases.append(("样例", "abc 123 !\n"))
    cases.append(("纯字母", "abcdefghij\n"))
    cases.append(("纯标点", "!@#$%^&*()\n"))
    cases.append(("只有空格", "    \n"))
    for _ in range(3):
        cases.append(("随机文本", random_line(rng, rng.randint(5, 40))))
    cases.append(("长度 5000", random_line(rng, 5000)))
    cases.append(("长度 10000", random_line(rng, 10000)))
    cases.append(("字母数字空格均衡", ("a1 " * 3000) + "\n"))
    return cases

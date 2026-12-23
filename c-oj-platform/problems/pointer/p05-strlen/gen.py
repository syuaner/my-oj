import random
import string


def generate():
    rng = random.Random(205)
    alphabet = string.ascii_letters + string.digits + " .,!?-"

    def line_of(n):
        return "".join(rng.choice(alphabet) for _ in range(n)) + "\n"

    cases = []
    cases.append(("样例", "hello world\n"))
    cases.append(("单个字符", "x\n"))
    cases.append(("全是空格", "     \n"))
    cases.append(("含标点", "C is fun! really?\n"))
    for _ in range(3):
        cases.append(("小随机", line_of(rng.randint(5, 30))))
    cases.append(("长度 1000", line_of(1000)))
    cases.append(("长度 5000", line_of(5000)))
    cases.append(("以空格结尾", line_of(100) + "   \n"))
    return cases

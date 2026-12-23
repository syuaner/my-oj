import random
import string


def generate():
    rng = random.Random(402)
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()[]{}"

    def line():
        return " ".join(rng.choice(alphabet) for _ in range(3)) + "\n"

    def block(n):
        return "".join(line() for _ in range(n))

    cases = []
    cases.append(("样例", "q w e\nA B C\n"))
    cases.append(("大小写与数字", "a A 0\nZ z 9\n"))
    cases.append(("重复字符", "a a a\nB B B\n"))
    cases.append(("标点符号", "@ ! ~\n( ) *\n"))
    for n in (10, 20, 40):
        cases.append(("随机字符", block(n)))
    cases.append(("500 行", block(500)))
    cases.append(("1000 行", block(1000)))
    cases.append(("极值字符", "~ 0 A\nz Z 9\n"))
    return cases

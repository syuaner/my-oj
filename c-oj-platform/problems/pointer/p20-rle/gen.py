import random
import string


def generate():
    rng = random.Random(220)
    cases = []
    cases.append(("样例", "aaabbc\n"))
    cases.append(("单字符", "a\n"))
    cases.append(("全部相同", "a" * 50 + "\n"))
    cases.append(("交替字符", "ab" * 20 + "\n"))
    cases.append(("长连续段", "a" * 1000 + "b" * 1000 + "\n"))
    for _ in range(2):
        cases.append(("随机字符串", "".join(rng.choice(string.ascii_lowercase)
                                          for _ in range(rng.randint(100, 1000))) + "\n"))
    cases.append(("长度 50000", "".join(rng.choice("abcde") for _ in range(50000)) + "\n"))
    cases.append(("长度 100000 随机", "".join(rng.choice(string.ascii_lowercase)
                                            for _ in range(100000)) + "\n"))
    cases.append(("长度 100000 全相同", "z" * 100000 + "\n"))
    return cases

import random
import string


def word(rng, n):
    return "".join(rng.choice(string.ascii_lowercase) for _ in range(n))


def generate():
    rng = random.Random(206)
    cases = []
    cases.append(("样例", "abc de\n"))
    cases.append(("单字符", "a b\n"))
    cases.append(("相同单词", "xyz xyz\n"))
    for _ in range(4):
        cases.append(("随机单词", "%s %s\n" % (word(rng, rng.randint(1, 20)),
                                            word(rng, rng.randint(1, 20)))))
    cases.append(("长度 100", "%s %s\n" % (word(rng, 100), word(rng, 100))))
    cases.append(("长度 100 相同", "%s %s\n" % ("a" * 100, "a" * 100)))
    cases.append(("一长一短", "%s %s\n" % (word(rng, 100), "z")))
    return cases

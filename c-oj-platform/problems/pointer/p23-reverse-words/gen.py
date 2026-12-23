import random
import string


def sentence(rng, words, max_len=10):
    return " ".join("".join(rng.choice(string.ascii_lowercase)
                            for _ in range(rng.randint(1, max_len))) for _ in range(words)) + "\n"


def fitted(rng, target):
    words = []
    total = 0
    while True:
        word = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(1, 10)))
        add = len(word) + (1 if words else 0)
        if words and total + add > target:
            break
        words.append(word)
        total += add
    return " ".join(words) + "\n"


def generate():
    rng = random.Random(223)
    cases = []
    cases.append(("样例", "hello world c\n"))
    cases.append(("单个单词", "onlyone\n"))
    cases.append(("两个单词", "first second\n"))
    for _ in range(3):
        cases.append(("随机短句", sentence(rng, rng.randint(2, 30))))
    cases.append(("长度约 5000", fitted(rng, 5000)))
    cases.append(("长度 10000", fitted(rng, 10000)))
    cases.append(("2000 个单词", sentence(rng, 2000, 3)))
    cases.append(("单字符单词", " ".join(["a"] * 500) + "\n"))
    return cases

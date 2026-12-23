import random
import string


def sentence(rng, words, max_len=10):
    return " ".join("".join(rng.choice(string.ascii_lowercase)
                            for _ in range(rng.randint(1, max_len))) for _ in range(words)) + "\n"


def fitted(rng, target, max_len=10):
    words = []
    total = 0
    while True:
        word = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(1, max_len)))
        add = len(word) + (1 if words else 0)
        if words and total + add > target:
            break
        words.append(word)
        total += add
    return " ".join(words) + "\n"


def generate():
    rng = random.Random(219)
    cases = []
    cases.append(("样例", "i love programming\n"))
    cases.append(("单词长度相同", "ab cd ef\n"))
    cases.append(("只有一个单词", "single\n"))
    for _ in range(3):
        cases.append(("随机短句", sentence(rng, rng.randint(1, 30))))
    cases.append(("长度约 5000", fitted(rng, 5000)))
    cases.append(("长度 10000", fitted(rng, 10000)))
    cases.append(("最长单词在最后", "a bb ccc dddd\n"))
    cases.append(("多个最长并列", "aa bb cc dd\n"))
    return cases

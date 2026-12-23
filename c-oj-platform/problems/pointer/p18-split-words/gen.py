import random
import string


def sentence(rng, words, max_len=10):
    return " ".join("".join(rng.choice(string.ascii_lowercase)
                            for _ in range(rng.randint(1, max_len))) for _ in range(words)) + "\n"


def fitted(rng, target, max_len=10):
    # 生成总长度不超过 target 的句子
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
    rng = random.Random(218)
    cases = []
    cases.append(("样例", "hello world from c\n"))
    cases.append(("单个单词", "abc\n"))
    cases.append(("两个单词", "a b\n"))
    for _ in range(3):
        cases.append(("随机短句", sentence(rng, rng.randint(1, 20))))
    cases.append(("长度约 5000", fitted(rng, 5000)))
    cases.append(("长度 10000", fitted(rng, 10000)))
    cases.append(("2000 个单词", sentence(rng, 2000, 3)))
    cases.append(("单词长度悬殊", "a " * 500 + "abcdefghij\n"))
    return cases

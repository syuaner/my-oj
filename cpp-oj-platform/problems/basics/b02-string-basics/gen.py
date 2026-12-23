import random
import string


def rand_words(rng, target_len, alphabet):
    chars = []
    while len(chars) < target_len:
        if chars and chars[-1] != " " and rng.random() < 0.12 and len(chars) + 1 < target_len:
            chars.append(" ")
        else:
            chars.append(rng.choice(alphabet))
    if chars[0] == " ":
        chars[0] = "a"
    if chars[-1] == " ":
        chars[-1] = "Z"
    return "".join(chars)


def generate():
    rng = random.Random(1002)
    alpha = string.ascii_letters + string.digits + "+-_!."
    cases = []
    cases.append(("样例", "Hello C++ World! C++\nC++\n"))
    cases.append(("不重叠重复", "aaaaa\naa\n"))
    cases.append(("未命中与单字符", "a\nb\n"))

    for i in range(3):
        n = rng.randint(80, 500)
        s = rand_words(rng, n, alpha)
        sub_len = rng.randint(1, 5)
        start = rng.randint(0, n - sub_len)
        sub = s[start:start + sub_len].strip() or "a"
        cases.append((f"中等随机 #{i + 1}", f"{s}\n{sub}\n"))

    cases.append(("周期模式高命中", "ababa" * 4000 + "\naba\n"))
    for i in range(2):
        n = 15000 + i * 5000
        s = rand_words(rng, n, "abcABC123")
        sub = "ab" if i == 0 else "AB"
        cases.append((f"长串 #{i + 1}", f"{s}\n{sub}\n"))

    big_s = rand_words(rng, 100000, "abcdefABCDEF0123")
    cases.append(("最大规模", f"{big_s}\nabc\n"))
    return cases

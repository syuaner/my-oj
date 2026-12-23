import random
import string

ALPHABET = string.ascii_letters + string.digits + "_-!@#$%^&*"


def rand_str(rng, length):
    return "".join(rng.choice(ALPHABET) for _ in range(length))


def build(pairs):
    lines = [str(len(pairs))]
    for a, b in pairs:
        lines.append(a)
        lines.append(b)
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(3003)
    cases = []
    cases.append(("样例", "3\nhello_\nworld\n\ncpp\nabc\n\n"))
    cases.append(("全空与单字符", build([("", ""), ("a", ""), ("", "b"), ("x", "y")])))
    cases.append(("特殊符号", build([("C++", "17/20"), ("new[]", "+delete[]"), ("a_b", "c-d")])))
    for i in range(3):
        t = rng.randint(10, 20)
        pairs = [(rand_str(rng, rng.randint(0, 80)), rand_str(rng, rng.randint(0, 80))) for _ in range(t)]
        cases.append((f"中等随机 #{i+1}", build(pairs)))
    for i in range(3):
        t = 10
        pairs = [(rand_str(rng, rng.randint(500, 2000)), rand_str(rng, rng.randint(500, 2000))) for _ in range(t)]
        cases.append((f"长串拼接 #{i+1}", build(pairs)))
    pairs = [(rand_str(rng, rng.randint(1000, 4000)), rand_str(rng, rng.randint(1000, 4000))) for _ in range(50)]
    cases.append(("最大规模", build(pairs)))
    return cases

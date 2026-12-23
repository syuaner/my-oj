import random
import string


def rand_line(rng, n):
    alpha = string.ascii_letters + string.digits + "!@#+-_.,"
    chars = []
    while len(chars) < n:
        if chars and chars[-1] != " " and len(chars) + 1 < n and rng.random() < 0.12:
            chars.append(" ")
        else:
            chars.append(rng.choice(alpha))
    if chars[0] == " ":
        chars[0] = "a"
    if chars[-1] == " ":
        chars[-1] = "z"
    return "".join(chars)


def make_case(lines):
    return f"{len(lines)}\n" + "\n".join(lines) + "\n"


def generate():
    rng = random.Random(2003)
    cases = []
    cases.append(("样例", "2\nHello C++ World!\nAEIOU aeiou 123\n"))
    cases.append(("无元音与纯符号", make_case(["bcdfghjklmnpqrstvwxyz", "0123456789 !@#$%", "Y y Y"])))
    cases.append(("全元音与混合", make_case(["aeiouAEIOU", "a", "Z", "The quick brown fox jumps over the lazy dog."])))
    for i, (t, length) in enumerate([(10, 50), (20, 100), (25, 200)], 1):
        cases.append((f"中等随机 #{i}", make_case([rand_line(rng, length) for _ in range(t)])))
    for i, (t, length) in enumerate([(10, 2000), (10, 5000), (8, 10000)], 1):
        cases.append((f"长串 #{i}", make_case([rand_line(rng, length) for _ in range(t)])))
    cases.append(("最大规模", make_case([rand_line(rng, 20000) for _ in range(10)])))
    return cases

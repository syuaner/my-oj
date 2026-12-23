import random
import string


def word(rng):
    return "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(1, 12)))


def build(rng, n, m):
    lines = [str(n)]
    words = [word(rng) for _ in range(n)]
    lines.extend(words)
    lines.append(str(m))
    for _ in range(m):
        lines.append("%d %d" % (rng.randint(1, n), rng.randint(1, n)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(216)
    cases = []
    cases.append(("样例", "3\none\ntwo\nthree\n2\n1 3\n2 3\n"))
    cases.append(("n=1", "1\nsolo\n1\n1 1\n"))
    cases.append(("i = j", "3\na\nb\nc\n3\n1 1\n2 2\n3 3\n"))
    for _ in range(3):
        cases.append(("小规模随机", build(rng, rng.randint(2, 20), rng.randint(3, 20))))
    cases.append(("n=m=1000", build(rng, 1000, 1000)))
    cases.append(("n=2000 m=2000", build(rng, 2000, 2000)))
    cases.append(("n=2000 单字符", "2000\n" + "\n".join("a" for _ in range(2000)) + "\n2000\n"
                  + "\n".join("%d %d" % (rng.randint(1, 2000), rng.randint(1, 2000))
                              for _ in range(2000)) + "\n"))
    letters = [chr(97 + i // 26) + chr(97 + i % 26) for i in range(50)]
    cases.append(("n=50 交换相邻", "50\n" + "\n".join(letters) + "\n25\n"
                  + "\n".join("%d %d" % (i, i + 1) for i in range(1, 26)) + "\n"))
    return cases

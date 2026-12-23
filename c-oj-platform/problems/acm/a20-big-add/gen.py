import random


def rand_num(rng, digits):
    if digits == 1:
        return str(rng.randint(0, 9))
    first = str(rng.randint(1, 9))
    rest = "".join(str(rng.randint(0, 9)) for _ in range(digits - 1))
    return first + rest


def generate():
    rng = random.Random(420)
    cases = []
    cases.append(("样例", "2\n1 2\n112233445566778899 998877665544332211\n"))
    cases.append(("单个数", "2\n0 0\n5 7\n"))
    cases.append(("进位链", "2\n999999999999 1\n123456789 987654321\n"))
    cases.append(("不同长度", "3\n1 1000\n999 1\n12345 67890\n"))
    for _ in range(3):
        parts = ["20\n"]
        for _ in range(20):
            parts.append("%s %s\n" % (rand_num(rng, rng.randint(1, 20)),
                                      rand_num(rng, rng.randint(1, 20))))
        cases.append(("随机 20 组", "".join(parts)))
    parts = ["50\n"]
    for _ in range(50):
        parts.append("%s %s\n" % (rand_num(rng, rng.randint(1, 100)),
                                  rand_num(rng, rng.randint(1, 100))))
    cases.append(("随机 50 组", "".join(parts)))
    parts = ["10\n"]
    for _ in range(10):
        parts.append("%s %s\n" % ("9" * 1000, "1"))
    cases.append(("长度 1000 的进位链", "".join(parts)))
    parts = ["100\n"]
    for _ in range(100):
        parts.append("%s %s\n" % (rand_num(rng, 1000), rand_num(rng, 1000)))
    cases.append(("100 组 × 1000 位", "".join(parts)))
    return cases

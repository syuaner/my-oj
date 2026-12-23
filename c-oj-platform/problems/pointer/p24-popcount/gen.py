import random


def generate():
    rng = random.Random(224)
    cases = []
    cases.append(("样例", "3\n0\n7\n4294967295\n"))
    cases.append(("全 1 与全 0", "2\n4294967295\n0\n"))
    cases.append(("2 的幂", "8\n1\n2\n4\n8\n16\n1073741824\n2147483648\n4294967295\n"))
    small = [rng.randint(0, 255) for _ in range(10)]
    cases.append(("小数值", "%d\n%s\n" % (len(small), "\n".join(map(str, small)))))
    for _ in range(2):
        vals = [rng.randint(0, 2 ** 32 - 1) for _ in range(100)]
        cases.append(("随机 100 个", "%d\n%s\n" % (len(vals), "\n".join(map(str, vals)))))
    vals = [rng.randint(0, 2 ** 32 - 1) for _ in range(500)]
    cases.append(("随机 500 个", "%d\n%s\n" % (len(vals), "\n".join(map(str, vals)))))
    vals = [rng.randint(0, 2 ** 32 - 1) for _ in range(200)]
    cases.append(("随机 200 个", "%d\n%s\n" % (len(vals), "\n".join(map(str, vals)))))
    vals = [rng.randint(0, 2 ** 32 - 1) for _ in range(1000)]
    cases.append(("1000 个", "%d\n%s\n" % (len(vals), "\n".join(map(str, vals)))))
    vals = [2 ** 32 - 1 - rng.randint(0, 3) for _ in range(1000)]
    cases.append(("大量接近全 1", "%d\n%s\n" % (len(vals), "\n".join(map(str, vals)))))
    return cases

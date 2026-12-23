import random


def group(rng, n, odd_count, odd_values=None):
    odd_count = min(odd_count, n)
    vals = []
    pool = odd_values or [-9, -7, -5, -3, -1, 1, 3, 5, 7, 9]
    for _ in range(odd_count):
        vals.append(rng.choice(pool))
    while len(vals) < n:
        vals.append(rng.choice([-1000, -500, -42, 0, 2, 4, 6, 8, 1000, 12]))
    rng.shuffle(vals)
    return "%d %s" % (n, " ".join(map(str, vals)))


def block(rng, groups, n_max=10, odd_max=8):
    return "\n".join(group(rng, rng.randint(1, n_max), rng.randint(0, odd_max))
                     for _ in range(groups)) + "\n"


def generate():
    rng = random.Random(404)
    cases = []
    cases.append(("样例", "3 1 2 3\n2 2 4\n"))
    cases.append(("全是偶数", group(rng, 6, 0) + "\n"))
    cases.append(("含负奇数", "4 -3 -5 2 4\n"))
    cases.append(("单个数", "1 7\n"))
    for _ in range(3):
        cases.append(("随机 20 组", block(rng, 20)))
    cases.append(("100 个数的组", block(rng, 20, 100, 5)))
    cases.append(("500 组", block(rng, 500, 6, 3)))
    vals = [9] * 18 + [2, 4]
    cases.append(("乘积接近边界", "20 " + " ".join(map(str, vals)) + "\n"))
    return cases

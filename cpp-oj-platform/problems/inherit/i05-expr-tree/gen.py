import random


def gen_expr(rng, depth, max_mul=2, val_lo=-10, val_hi=10):
    if depth <= 0 or (depth <= 2 and rng.random() < 0.25):
        return str(rng.randint(val_lo, val_hi))
    choices = ["+", "~"]
    if max_mul > 0:
        choices.append("*")
    op = rng.choice(choices)
    if op == "~":
        return "~ " + gen_expr(rng, depth - 1, max_mul, val_lo, val_hi)
    if op == "*":
        l = gen_expr(rng, depth - 1, max_mul - 1, -5, 5)
        r = gen_expr(rng, depth - 1, max_mul - 1, -5, 5)
        return f"* {l} {r}"
    l = gen_expr(rng, depth - 1, max_mul, val_lo, val_hi)
    r = gen_expr(rng, depth - 1, max_mul, val_lo, val_hi)
    return f"+ {l} {r}"


def make_case(exprs):
    return f"{len(exprs)}\n" + "\n".join(exprs) + "\n"


def generate():
    rng = random.Random(5501)
    cases = []
    cases.append(("样例", "3\n+ 3 * 4 5\n~ 7\n* + 2 3 ~ + 1 4\n"))
    cases.append(("单数字与负常量", make_case(["0", "42", "-9999999999", "~ -12345678901"])))
    cases.append(("连续取负链", make_case(["~ 5", "~ ~ 5", "~ ~ ~ 5", "~ ~ ~ ~ ~ ~ ~ ~ ~ -8"])))
    cases.append(("左右结合与嵌套", make_case([
        "+ + + 1 2 3 4",
        "* * * 2 3 4 5",
        "+ * ~ 3 4 * 5 ~ 6",
        "~ * + ~ 1 2 + 3 ~ 4",
    ])))

    for idx in range(3):
        t = rng.randint(5, 10)
        exprs = [gen_expr(rng, rng.randint(3, 5), max_mul=2) for _ in range(t)]
        cases.append((f"中等随机树 #{idx + 1}", make_case(exprs)))

    # 8: 大数 long long 运算
    cases.append(("大数 long long", make_case([
        "* 1000000 1000000",
        "+ * 3000000 4000000 ~ * 2000000 5000000",
        "* + 100000000 200000000 + 30000000 40000000",
        "+ + 1000000000000 2000000000000 ~ 500000000000",
    ])))

    # 9: 深层嵌套（防溢出：多用 + 和 ~）
    deep_exprs = []
    for _ in range(10):
        s = "1"
        for step in range(80):
            if step % 3 == 0:
                s = f"~ {s}"
            else:
                s = f"+ {rng.randint(-50, 50)} {s}"
        deep_exprs.append(s)
    cases.append(("深层链式嵌套", make_case(deep_exprs)))

    # 10: 最大规模 T=50
    big_exprs = []
    for _ in range(50):
        big_exprs.append(gen_expr(rng, 7, max_mul=2, val_lo=-20, val_hi=20))
    cases.append(("最大规模 T=50", make_case(big_exprs)))
    return cases

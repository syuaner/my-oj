import random
import string


def make_case(arr1, t1, arr2, t2, s, ch):
    lines = [
        f"{len(arr1)} {t1}",
        " ".join(map(str, arr1)),
        f"{len(arr2)} {t2}",
        " ".join(map(str, arr2)),
        f"{s if s else '-'} {ch}",
    ]
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(6401)
    cases = []
    cases.append((
        "样例",
        "5 30\n10 20 30 40 50\n4 99\n1 2 3 4\nhello l\n",
    ))
    cases.append(("全空区间", make_case([], 5, [], 0, "", "a")))
    cases.append(("单元素命中与未命中", make_case([7], 7, [9], 8, "x", "x")))
    cases.append(("首尾命中与重复元素", make_case([5, 5, 5, 5], 5, [1, 2, 3, 2, 1], 1, "abacaba", "c")))

    alphabet = string.ascii_lowercase + string.digits
    for idx in range(3):
        n1 = rng.randint(20, 100)
        n2 = rng.randint(20, 100)
        arr1 = [rng.randint(-50, 50) for _ in range(n1)]
        arr2 = [rng.randint(-50, 50) for _ in range(n2)]
        t1 = rng.choice(arr1) if idx % 2 == 0 else 999
        t2 = rng.choice(arr2) if idx % 2 == 1 else -999
        s = "".join(rng.choice(alphabet) for _ in range(rng.randint(20, 100)))
        ch = rng.choice(s) if idx != 1 else "Z"
        cases.append((f"中等随机 #{idx + 1}", make_case(arr1, t1, arr2, t2, s, ch)))

    for idx, n in enumerate([1000, 2000], 1):
        arr1 = [rng.randint(-10000, 10000) for _ in range(n)]
        arr2 = [rng.randint(-10000, 10000) for _ in range(n - 1)]
        s = "".join(rng.choice(alphabet) for _ in range(n))
        cases.append((
            f"较大规模 n={n}",
            make_case(arr1, arr1[n // 2], arr2, 999999, s, s[-1]),
        ))

    n = 5000
    arr1 = [rng.randint(-100000, 100000) for _ in range(n)]
    arr2 = [rng.randint(-100000, 100000) for _ in range(n)]
    s = "".join(rng.choice(alphabet) for _ in range(n))
    cases.append((
        "最大规模 n=5000",
        make_case(arr1, arr1[-1], arr2, arr2[0], s, "Z"),
    ))
    return cases

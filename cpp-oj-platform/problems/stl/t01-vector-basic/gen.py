import random


def make_case(arr, queries):
    return (
        f"{len(arr)} {len(queries)}\n"
        + " ".join(map(str, arr)) + "\n"
        + " ".join(map(str, queries)) + "\n"
    )


def generate():
    rng = random.Random(6101)
    cases = []
    cases.append(("样例", "7 3\n5 2 8 2 5 1 8\n2 4 8\n"))
    cases.append(("单元素", make_case([42], [42, 0, -42])))
    cases.append(("全部相同", make_case([-7] * 50, [-7, -8, 7, 0])))

    for idx in range(3):
        n = rng.randint(50, 300)
        q = rng.randint(30, 100)
        pool = [rng.randint(-500, 500) for _ in range(max(10, n // 3))]
        arr = [rng.choice(pool) for _ in range(n)]
        queries = [rng.choice(pool) if rng.random() < 0.5 else rng.randint(-600, 600) for _ in range(q)]
        cases.append((f"中等随机 #{idx + 1}", make_case(arr, queries)))

    for idx, n in enumerate([3000, 10000, 20000], 1):
        q = n
        arr = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        # 加入一些重复值
        for j in range(0, n, 5):
            arr[j] = arr[j // 2]
        queries = [arr[rng.randrange(n)] if rng.random() < 0.5 else rng.randint(-1000000000, 1000000000) for _ in range(q)]
        cases.append((f"较大规模 n={n}", make_case(arr, queries)))

    n = 50000
    q = 50000
    arr = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
    for j in range(0, n, 3):
        arr[j] = arr[j // 3]
    queries = [arr[rng.randrange(n)] if rng.random() < 0.5 else rng.randint(-1000000000, 1000000000) for _ in range(q)]
    cases.append(("最大规模 n=50000", make_case(arr, queries)))
    return cases

import random


def make_case(k, words, per_line=12):
    lines = [str(k)]
    for i in range(0, len(words), per_line):
        lines.append(" ".join(words[i:i + per_line]))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(6301)
    cases = []
    cases.append((
        "样例",
        "3\napple banana apple cherry banana apple date cherry\n",
    ))
    cases.append((
        "k 大于不同单词数",
        make_case(10, ["cpp", "stl", "cpp", "map", "stl", "cpp"]),
    ))
    cases.append((
        "单一单词重复",
        make_case(5, ["hello"] * 25),
    ))

    for idx in range(3):
        vocab = [f"Word{i}" if i % 2 == 0 else f"word{i}" for i in range(30 + idx * 20)]
        n = 500 + idx * 500
        words = [rng.choice(vocab) for _ in range(n)]
        k = rng.randint(5, len(vocab))
        cases.append((f"中等文本 #{idx + 1}", make_case(k, words)))

    for idx, n in enumerate([5000, 15000, 30000], 1):
        vocab = [f"tok_{i:04d}" for i in range(300 * idx)]
        # Zipf-like weights
        weights = [1.0 / (i + 1) ** 0.8 for i in range(len(vocab))]
        words = rng.choices(vocab, weights=weights, k=n)
        k = min(50 * idx, len(vocab))
        cases.append((f"较大规模 n={n}", make_case(k, words, per_line=20)))

    vocab = [f"w{i:05d}" for i in range(5000)]
    weights = [1.0 / (i + 1) ** 0.7 for i in range(len(vocab))]
    words = rng.choices(vocab, weights=weights, k=100000)
    cases.append(("最大规模 n=100000", make_case(200, words, per_line=25)))
    return cases

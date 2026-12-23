def solve(text):
    tokens = list(map(int, text.split()))
    n, m, idx, delta = tokens[0], tokens[1], tokens[2], tokens[3]
    a = tokens[4:4 + n]
    b = tokens[4 + n:4 + n + m]
    sum_a = sum(a)
    sum_moved = sum_a + (delta if n > 0 else 0)
    sum_d = sum(b)
    return f"{n} {sum_a}\n{n} {sum_moved}\n{m} {sum_d}\nOK\n"

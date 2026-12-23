import random


def make_case(rng, q, print_every):
    lines = [str(q)]
    sz = 0
    for i in range(1, q + 1):
        if i % print_every == 0 or i == q:
            lines.append("PRINT")
        else:
            r = rng.random()
            if r < 0.55:
                lines.append(f"PUSH {rng.randint(-10**9, 10**9)}")
                sz += 1
            else:
                lines.append("POP")
                sz = max(0, sz - 1)
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(2005)
    cases = []
    cases.append(("样例", "8\nPOP\nPRINT\nPUSH 10\nPUSH 20\nPUSH 30\nPRINT\nPOP\nPRINT\n"))
    cases.append(("连续空表 POP", "9\nPOP\nPOP\nPRINT\nPUSH -5\nPOP\nPOP\nPRINT\nPUSH 99\nPRINT\n"))
    cases.append(("删空再插", "12\nPUSH 1\nPUSH 2\nPRINT\nPOP\nPOP\nPRINT\nPUSH 3\nPUSH 4\nPUSH 5\nPOP\nPRINT\nPOP\n"))
    for i, (q, pe) in enumerate([(50, 10), (200, 40), (500, 100)], 1):
        cases.append((f"中等随机 #{i}", make_case(rng, q, pe)))
    for i, (q, pe) in enumerate([(3000, 1000), (8000, 2500), (15000, 5000)], 1):
        cases.append((f"较大随机 #{i}", make_case(rng, q, pe)))
    cases.append(("最大规模", make_case(rng, 50000, 25000)))
    return cases

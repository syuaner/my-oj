import random
import string


def generate():
    rng = random.Random(210)

    def words(n, max_len=20):
        rows = [str(n)]
        for _ in range(n):
            rows.append("".join(rng.choice(string.ascii_lowercase)
                                for _ in range(rng.randint(1, max_len))))
        return "\n".join(rows) + "\n"

    cases = []
    cases.append(("样例", "4\npear\napple\nzoo\nbanana\n"))
    cases.append(("n=1", "1\nhello\n"))
    cases.append(("全部相同", "5\nabc\nabc\nabc\nabc\nabc\n"))
    for _ in range(2):
        cases.append(("小规模随机", words(rng.randint(10, 40))))
    cases.append(("含前缀关系", "6\na\nab\nabc\nabcd\nb\nba\n"))
    cases.append(("n=1000", words(1000)))
    cases.append(("n=2000", words(2000)))
    cases.append(("n=2000 短单词", words(2000, 3)))
    cases.append(("n=2000 长单词", words(2000, 20)))
    return cases

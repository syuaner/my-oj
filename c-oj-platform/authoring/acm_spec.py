"""ACM-ICPC 经典入门 10 题（多组数据 / EOF 风格）。"""

# ---------------------------------------------------------------- A01
A01 = {
    "chapter": "acm",
    "slug": "a01-a-plus-b",
    "order": 1,
    "title": "A+B Problem（多组数据）",
    "difficulty": 1,
    "tags": ["多组数据", "EOF", "读入"],
    "summary": "最经典的入门题：每行两个整数，读到文件结束，逐行输出和。",
    "time_limit_ms": 1000,
    "constraints": [
        "`-10^9 <= a, b <= 10^9`",
        "输入包含 `1` 到 `1000` 组数据，每行恰好两个整数",
        "读到文件结束（EOF）为止，没有组数前缀",
        "结果用 `long long` 保存更稳妥",
    ],
    "out_of_scope": [
        "不会用 `0 0` 表示输入结束",
        "不会出现空行或非法字符",
        "不需要输出组号或空行",
    ],
    "hints": [
        "`while (scanf(\"%lld %lld\", &a, &b) == 2)` 是 ACM 题读取多组数据的标准写法",
        "`scanf` 返回成功读入的变量个数，读到 EOF 时返回 `EOF`（负数）",
        "不要用 `for` 循环写死组数——题目没有告诉你有多少组",
    ],
    "scales": ["样例（3 组）", "单组与负数", "随机 5–20 组", "随机 300–500 组", "1000 组边界值"],
    "samples": [{"input": "1 2\n3 4\n5 6\n", "output": "3\n7\n11\n"}],
    "statement": r"""
## 题目描述

这是最经典的 ACM 入门题：读入多组整数对，对每组输出它们的和。

## 输入格式

多行，每行两个整数 $a$、$b$，直到文件结束（EOF）。

## 输出格式

每组数据输出一行，表示 $a+b$。

## 说明

题面没有给出数据组数，必须一直读到 EOF。注意 $a+b$ 可能超过 `int` 范围。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    long long a, b;
    while (scanf("%lld %lld", &a, &b) == 2) {
        printf("%lld\n", a + b);
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(rng, count):
    lines = []
    for _ in range(count):
        lines.append("%d %d" % (rng.randint(-10 ** 9, 10 ** 9),
                                rng.randint(-10 ** 9, 10 ** 9)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(401)
    cases = []
    cases.append(("样例", "1 2\n3 4\n5 6\n"))
    cases.append(("单组零", "0 0\n"))
    cases.append(("负数", "-5 3\n-7 -8\n100 -100\n"))
    cases.append(("边界值", "1000000000 1000000000\n-1000000000 -1000000000\n"
                           "1000000000 -1000000000\n"))
    for n in (5, 10, 20):
        cases.append(("随机多组", block(rng, n)))
    for n in (300, 500):
        cases.append(("较多组", block(rng, n)))
    cases.append(("1000 组", block(rng, 1000)))
    return cases
""",
    "brute": r"""
def solve(text):
    out = []
    for line in text.strip().split("\n"):
        a, b = map(int, line.split())
        out.append(str(a + b))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A02
A02 = {
    "chapter": "acm",
    "slug": "a02-ascii-sort",
    "order": 2,
    "title": "ASCII 码排序",
    "difficulty": 1,
    "tags": ["多组数据", "排序", "字符"],
    "summary": "每行三个字符，按 ASCII 码从小到大输出，练习字符比较与交换。",
    "time_limit_ms": 1000,
    "constraints": [
        "每行三个可见字符，用空格分隔",
        "字符取自字母、数字和常见标点，不含空格",
        "输入行数在 `1` 到 `1000` 之间，读到 EOF 为止",
        "按 ASCII 码升序输出（大写字母在小写字母之前）",
    ],
    "out_of_scope": [
        "不会出现中文等多字节字符",
        "不会出现空行",
        "字符可以重复",
        "不需要去重",
    ],
    "hints": [
        "用 `while (scanf(\" %c %c %c\", &a, &b, &c) == 3)` 读取，注意格式串开头的空格",
        "`%c` 不会跳过空白字符，前面加空格才能跳过换行",
        "三个字符两两比较交换即可，或者先存进数组再排序",
    ],
    "scales": ["样例（两行）", "大小写与数字", "重复字符", "标点符号",
               "500–1000 行随机字符"],
    "samples": [
        {"input": "q w e\nA B C\n", "output": "e q w\nA B C\n"},
    ],
    "statement": r"""
## 题目描述

读入若干组字符，每组三个字符。把每组字符按 ASCII 码从小到大排序后输出。

## 输入格式

多行，每行三个字符，用空格分隔，直到文件结束（EOF）。

## 输出格式

每组输出一行，三个字符按 ASCII 码升序排列，用空格分隔。

## 说明

ASCII 码顺序中 `A`–`Z` < `a`–`z`，数字 `0`–`9` 排在大写字母之前。字符可能重复。
""",
    "solution": r"""
#include <stdio.h>

static void swap_char(char *x, char *y) {
    char t = *x;
    *x = *y;
    *y = t;
}

int main(void) {
    char a, b, c;
    while (scanf(" %c %c %c", &a, &b, &c) == 3) {
        if (a > b) swap_char(&a, &b);
        if (a > c) swap_char(&a, &c);
        if (b > c) swap_char(&b, &c);
        printf("%c %c %c\n", a, b, c);
    }
    return 0;
}
""",
    "gen": r"""
import random
import string


def generate():
    rng = random.Random(402)
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()[]{}"

    def line():
        return " ".join(rng.choice(alphabet) for _ in range(3)) + "\n"

    def block(n):
        return "".join(line() for _ in range(n))

    cases = []
    cases.append(("样例", "q w e\nA B C\n"))
    cases.append(("大小写与数字", "a A 0\nZ z 9\n"))
    cases.append(("重复字符", "a a a\nB B B\n"))
    cases.append(("标点符号", "@ ! ~\n( ) *\n"))
    for n in (10, 20, 40):
        cases.append(("随机字符", block(n)))
    cases.append(("500 行", block(500)))
    cases.append(("1000 行", block(1000)))
    cases.append(("极值字符", "~ 0 A\nz Z 9\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    out = []
    for line in text.strip().split("\n"):
        chars = sorted(line.split())
        out.append(" ".join(chars))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A03
A03 = {
    "chapter": "acm",
    "slug": "a03-distance",
    "order": 3,
    "title": "计算两点间的距离",
    "difficulty": 1,
    "tags": ["多组数据", "浮点", "数学"],
    "summary": "多组坐标求欧氏距离，保留两位小数，练习浮点输入输出。",
    "time_limit_ms": 1000,
    "constraints": [
        "`-1000 <= x1, y1, x2, y2 <= 1000`，坐标为实数",
        "输入行数在 `1` 到 `500` 之间，读到 EOF 为止",
        "输出保留两位小数",
    ],
    "out_of_scope": [
        "不需要考虑坐标重合的特殊输出",
        "不需要输出单位",
        "浮点误差在两位小数内可以接受",
    ],
    "hints": [
        "距离公式：$\\sqrt{(x_1-x_2)^2+(y_1-y_2)^2}$",
        "用 `double` 读入，`scanf(\"%lf\")`；输出用 `printf(\"%.2f\")`",
        "可以包含 `<math.h>` 调用 `sqrt`；手写平方也别用 `int` 截断",
    ],
    "scales": ["样例（3-4-5）", "重合点与负坐标", "随机 10 组", "随机 200 组", "500 组与边界坐标"],
    "samples": [{"input": "0 0 3 4\n", "output": "5.00\n"}],
    "statement": r"""
## 题目描述

给出平面上两点的坐标，计算并输出它们之间的欧氏距离。

## 输入格式

多行，每行四个实数 $x_1$、$y_1$、$x_2$、$y_2$，直到文件结束（EOF）。

## 输出格式

每组输出一行，距离保留两位小数。

## 说明

距离公式为

$$\sqrt{(x_1-x_2)^2+(y_1-y_2)^2}$$
""",
    "solution": r"""
#include <stdio.h>
#include <math.h>

int main(void) {
    double x1, y1, x2, y2;
    while (scanf("%lf %lf %lf %lf", &x1, &y1, &x2, &y2) == 4) {
        double dx = x1 - x2;
        double dy = y1 - y2;
        printf("%.2f\n", sqrt(dx * dx + dy * dy));
    }
    return 0;
}
""",
    "gen": r"""
import random


def line(rng):
    return "%.2f %.2f %.2f %.2f\n" % (rng.uniform(-1000, 1000), rng.uniform(-1000, 1000),
                                      rng.uniform(-1000, 1000), rng.uniform(-1000, 1000))


def block(rng, n):
    return "".join(line(rng) for _ in range(n))


def generate():
    rng = random.Random(403)
    cases = []
    cases.append(("样例", "0 0 3 4\n"))
    cases.append(("重合点与负坐标", "5 5 5 5\n-1 -2 -4 -6\n"))
    cases.append(("整数坐标", "0 0 6 8\n1 1 4 5\n"))
    cases.append(("随机 10 组", block(rng, 10)))
    cases.append(("随机 20 组", block(rng, 20)))
    cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("随机 200 组", block(rng, 200)))
    cases.append(("随机 200 组（二）", block(rng, 200)))
    cases.append(("500 组", block(rng, 500)))
    cases.append(("边界坐标", "1000 1000 -1000 -1000\n-1000 1000 1000 -1000\n"))
    return cases
""",
    "brute": r"""
import math


def solve(text):
    out = []
    for line in text.strip().split("\n"):
        x1, y1, x2, y2 = map(float, line.split())
        out.append("%.2f" % math.hypot(x1 - x2, y1 - y2))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A04
A04 = {
    "chapter": "acm",
    "slug": "a04-odd-product",
    "order": 4,
    "title": "奇数的乘积",
    "difficulty": 2,
    "tags": ["多组数据", "循环", "long long"],
    "summary": "每组读入 n 个数，求其中所有奇数的乘积；没有奇数时输出 1。",
    "time_limit_ms": 1000,
    "constraints": [
        "每组第一个整数 `n`（`1 <= n <= 100`），随后 `n` 个整数",
        "每个整数的绝对值不超过 `1000`",
        "每组中奇数的个数不超过 20，且乘积的绝对值不超过 `10^18`",
        "数据组数不超过 `500`，读到 EOF 为止",
        "负奇数也算奇数",
    ],
    "out_of_scope": [
        "不需要处理 n = 0",
        "不需要输出乘积的符号说明",
        "组内数字可能跨多行，按空白字符读取即可",
    ],
    "hints": [
        "用 `while (scanf(\"%d\", &n) == 1)` 读取每组",
        "`x % 2 != 0` 可以同时判断正奇数和负奇数",
        "乘积初始化为 `1`，这样没有奇数时正好输出 1；用 `long long` 保存乘积",
    ],
    "scales": ["样例（2 组）", "全是偶数", "含负奇数", "单个数", "随机 20–500 组与乘积边界"],
    "samples": [{"input": "3 1 2 3\n2 2 4\n", "output": "3\n1\n"}],
    "statement": r"""
## 题目描述

每组给出 $n$ 个整数，求其中所有奇数的乘积。如果这组数里没有奇数，输出 `1`。

## 输入格式

多组数据，读到文件结束（EOF）。每组先给出整数 $n$，随后给出 $n$ 个整数。

## 输出格式

每组输出一行，表示该组所有奇数的乘积。

## 说明

负奇数也是奇数，例如 `-3` 是奇数。没有奇数时乘积按 `1` 计算。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    int n;
    while (scanf("%d", &n) == 1) {
        long long product = 1;
        for (int i = 0; i < n; i++) {
            int x;
            if (scanf("%d", &x) != 1) return 0;
            if (x % 2 != 0) product *= x;
        }
        printf("%lld\n", product);
    }
    return 0;
}
""",
    "gen": r"""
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
""",
    "brute": r"""
def solve(text):
    tokens = text.split()
    pos = 0
    out = []
    while pos < len(tokens):
        n = int(tokens[pos]); pos += 1
        product = 1
        for _ in range(n):
            x = int(tokens[pos]); pos += 1
            if x % 2 != 0:
                product *= x
        out.append(str(product))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A05
A05 = {
    "chapter": "acm",
    "slug": "a05-square-cube-sum",
    "order": 5,
    "title": "平方和与立方和",
    "difficulty": 2,
    "tags": ["多组数据", "循环", "long long", "区间"],
    "summary": "区间内偶数的平方和与奇数的立方和，处理 m > n 的交换。",
    "time_limit_ms": 1000,
    "constraints": [
        "`0 <= m, n <= 1000`，两个数可能相等，也可能 `m > n`",
        "区间包含两端点，数据组数不超过 `1000`，读到 EOF 为止",
        "偶数的平方和与奇数的立方和都可用 `long long` 保存",
    ],
    "out_of_scope": [
        "不需要处理负数区间",
        "0 按偶数处理，`0^2 = 0`",
        "输出只有两个整数，空格分隔",
    ],
    "hints": [
        "先交换 `m`、`n`，保证从小到大遍历",
        "`i % 2 == 0` 累加 `1LL * i * i`，否则累加 `1LL * i * i * i`",
        "注意用 `1LL` 参与乘法，避免 `int` 溢出",
    ],
    "scales": ["样例（1 到 3）", "m > n 与单点区间", "随机 50 组", "随机 500 组", "1000 组与全区间"],
    "samples": [{"input": "1 3\n", "output": "4 28\n"}],
    "statement": r"""
## 题目描述

给定一个闭区间 $[m,n]$，求区间内所有偶数的平方和，以及所有奇数的立方和。

## 输入格式

多行，每行两个整数 $m$、$n$，直到文件结束（EOF）。$m$ 和 $n$ 的顺序不固定，可能 $m>n$。

## 输出格式

每组输出一行两个整数：偶数的平方和、奇数的立方和，用空格分隔。

## 说明

区间包含 $m$ 和 $n$ 本身。$0$ 视为偶数。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    int m, n;
    while (scanf("%d %d", &m, &n) == 2) {
        if (m > n) {
            int t = m;
            m = n;
            n = t;
        }
        long long even_sum = 0, odd_sum = 0;
        for (int i = m; i <= n; i++) {
            if (i % 2 == 0) {
                even_sum += 1LL * i * i;
            } else {
                odd_sum += 1LL * i * i * i;
            }
        }
        printf("%lld %lld\n", even_sum, odd_sum);
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(rng, n):
    return "".join("%d %d\n" % (rng.randint(0, 1000), rng.randint(0, 1000))
                   for _ in range(n))


def generate():
    rng = random.Random(405)
    cases = []
    cases.append(("样例", "1 3\n"))
    cases.append(("m > n", "10 2\n3 3\n"))
    cases.append(("包含 0", "0 4\n"))
    for _ in range(3):
        cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("随机 500 组", block(rng, 500)))
    cases.append(("随机 500 组（二）", block(rng, 500)))
    cases.append(("1000 组", block(rng, 1000)))
    cases.append(("全区间", "0 1000\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    out = []
    for line in text.strip().split("\n"):
        m, n = map(int, line.split())
        if m > n:
            m, n = n, m
        even = sum(i * i for i in range(m, n + 1) if i % 2 == 0)
        odd = sum(i ** 3 for i in range(m, n + 1) if i % 2 == 1)
        out.append("%d %d" % (even, odd))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A06
A06 = {
    "chapter": "acm",
    "slug": "a06-number-stats",
    "order": 6,
    "title": "数值统计",
    "difficulty": 1,
    "tags": ["多组数据", "计数", "哨兵"],
    "summary": "统计每组中负数、零、正数的个数，n = 0 时结束输入。",
    "time_limit_ms": 1000,
    "constraints": [
        "每组先给整数 `n`（`0 <= n <= 100`），`n = 0` 表示输入结束",
        "随后 `n` 个整数，绝对值不超过 `1000`",
        "数据组数不超过 `500`",
    ],
    "out_of_scope": [
        "不会出现 n < 0 的情况",
        "结束标记 0 本身不属于任何一组数据",
        "组内数字可能跨行，按空白字符读取即可",
    ],
    "hints": [
        "用 `while (scanf(\"%d\", &n) == 1 && n != 0)` 读取每组",
        "三个计数器分别统计 `< 0`、`== 0`、`> 0`",
        "输出顺序是负数、零、正数，别写反",
    ],
    "scales": ["样例（1 组）", "n = 1 多组", "全为 0", "没有负数", "随机 50–500 组"],
    "samples": [{"input": "5\n-1 0 1 2 3\n0\n", "output": "1 1 3\n"}],
    "statement": r"""
## 题目描述

统计每组数据中负数、零和正数的个数。

## 输入格式

多组数据。每组首先给出整数 $n$；若 $n=0$，表示输入结束。随后给出 $n$ 个整数。

## 输出格式

每组输出一行三个整数：负数个数、零的个数、正数个数，用空格分隔。

## 说明

`n = 0` 只是结束标记，不输出任何内容。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    int n;
    while (scanf("%d", &n) == 1 && n != 0) {
        int neg = 0, zero = 0, pos = 0;
        for (int i = 0; i < n; i++) {
            int x;
            if (scanf("%d", &x) != 1) return 0;
            if (x < 0) neg++;
            else if (x == 0) zero++;
            else pos++;
        }
        printf("%d %d %d\n", neg, zero, pos);
    }
    return 0;
}
""",
    "gen": r"""
import random


def group(rng, n, mode="mixed"):
    if mode == "zero":
        vals = [0] * n
    else:
        vals = []
        for _ in range(n):
            r = rng.random()
            if mode == "no_negative" and r < 0.4:
                vals.append(0)
            elif r < 0.4:
                vals.append(-rng.randint(1, 1000))
            elif r < 0.6:
                vals.append(0)
            else:
                vals.append(rng.randint(1, 1000))
    return "%d\n%s\n" % (n, " ".join(map(str, vals)))


def block(rng, groups):
    parts = [group(rng, rng.randint(1, 100)) for _ in range(groups)]
    parts.append("0\n")
    return "".join(parts)


def generate():
    rng = random.Random(406)
    cases = []
    cases.append(("样例", "5\n-1 0 1 2 3\n0\n"))
    cases.append(("n = 1 多组", "1\n-5\n1\n7\n1\n0\n0\n"))
    cases.append(("全为 0", group(rng, 3, "zero") + group(rng, 5, "zero") + "0\n"))
    cases.append(("没有负数", group(rng, 8, "no_negative") + "0\n"))
    for _ in range(3):
        cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("随机 500 组", block(rng, 500)))
    cases.append(("100 组 × n=100", block(rng, 100)))
    cases.append(("边界值", "4\n-1000 0 1000 1\n0\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    tokens = text.split()
    pos = 0
    out = []
    while pos < len(tokens):
        n = int(tokens[pos]); pos += 1
        if n == 0:
            break
        neg = zero = pos_count = 0
        for _ in range(n):
            x = int(tokens[pos]); pos += 1
            if x < 0:
                neg += 1
            elif x == 0:
                zero += 1
            else:
                pos_count += 1
        out.append("%d %d %d" % (neg, zero, pos_count))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A07
A07 = {
    "chapter": "acm",
    "slug": "a07-series-sum",
    "order": 7,
    "title": "数列的和",
    "difficulty": 2,
    "tags": ["多组数据", "浮点", "数学"],
    "summary": "n、√n、√√n……求前 m 项之和，练习浮点迭代。",
    "time_limit_ms": 1000,
    "constraints": [
        "`0 < n <= 10000`，`n` 为实数",
        "`1 <= m <= 100`",
        "数据组数不超过 `1000`，读到 EOF 为止",
        "输出保留两位小数",
    ],
    "out_of_scope": [
        "不涉及负数开方",
        "不需要输出每一项的值",
        "m 可能大于实际精度能区分的项数，按公式累加即可",
    ],
    "hints": [
        "第一项是 `n`，之后每次对上一项开平方：`x = sqrt(x)`",
        "累加 `m` 次，每次先加再开方（或先加后更新，注意顺序）",
        "用 `double`，输出 `%.2f`",
    ],
    "scales": ["样例（2 项）", "单个数与 m = 1", "小 n 大 m", "随机 50–500 组", "n = 10000 与 1000 组"],
    "samples": [{"input": "2 2\n", "output": "3.41\n"}],
    "statement": r"""
## 题目描述

给定实数 $n$ 和整数 $m$，数列定义如下：

$$a_1=n,\qquad a_{k+1}=\sqrt{a_k}$$

求前 $m$ 项的和。

## 输入格式

多行，每行两个数 $n$、$m$，直到文件结束（EOF）。

## 输出格式

每组输出一行，保留两位小数。

## 说明

例如 $n=2$、$m=2$ 时，和为 $2+\sqrt{2}\approx 3.41$。
""",
    "solution": r"""
#include <stdio.h>
#include <math.h>

int main(void) {
    double n;
    int m;
    while (scanf("%lf %d", &n, &m) == 2) {
        double sum = 0.0;
        double x = n;
        for (int i = 0; i < m; i++) {
            sum += x;
            x = sqrt(x);
        }
        printf("%.2f\n", sum);
    }
    return 0;
}
""",
    "gen": r"""
import random


def line(rng):
    return "%.2f %d\n" % (rng.uniform(0.01, 10000.0), rng.randint(1, 100))


def block(rng, n):
    return "".join(line(rng) for _ in range(n))


def generate():
    rng = random.Random(407)
    cases = []
    cases.append(("样例", "2 2\n"))
    cases.append(("n = 1，m = 1", "1.00 1\n"))
    cases.append(("小 n 大 m", "0.01 100\n"))
    for _ in range(3):
        cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("随机 500 组", block(rng, 500)))
    cases.append(("随机 500 组（二）", block(rng, 500)))
    cases.append(("n = 10000", "10000.00 100\n"))
    cases.append(("1000 组", block(rng, 1000)))
    return cases
""",
    "brute": r"""
import math


def solve(text):
    out = []
    for line in text.strip().split("\n"):
        n, m = line.split()
        n = float(n)
        m = int(m)
        total = 0.0
        x = n
        for _ in range(m):
            total += x
            x = math.sqrt(x)
        out.append("%.2f" % total)
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A08
A08 = {
    "chapter": "acm",
    "slug": "a08-prime-check",
    "order": 8,
    "title": "素数判定",
    "difficulty": 2,
    "tags": ["多组数据", "素数", "数论"],
    "summary": "判断区间内所有 n 使 n²+n+41 是否都为素数，经典表达式素数题。",
    "time_limit_ms": 1000,
    "constraints": [
        "`-39 <= x < y <= 50`",
        "对区间 `[x, y]` 内的每个整数 `n`，计算 `n^2 + n + 41`",
        "每组输出 `OK`（全部为素数）或 `Sorry`（存在合数）",
        "数据组数不超过 `100`，读到 EOF 为止",
    ],
    "out_of_scope": [
        "表达式的结果保证为正数",
        "不需要输出具体是哪个 n 不满足",
        "x 严格小于 y，区间至少包含两个整数",
    ],
    "hints": [
        "写一个 `is_prime(long long v)`，从 2 试除到 `sqrt(v)` 即可",
        "注意 2 是素数，1 和小于 1 的数不是素数",
        "`n = 40` 时表达式等于 `41^2`，是合数——这是本题的经典陷阱",
    ],
    "scales": ["样例（0–39 全素数）", "40 以上的合数", "负区间", "随机区间", "边界与 100 组"],
    "samples": [{"input": "0 39\n40 41\n", "output": "OK\nSorry\n"}],
    "statement": r"""
## 题目描述

对于表达式 $n^2+n+41$，给定区间 $[x,y]$，判断当 $n$ 取遍区间内所有整数时，表达式的值是否都为素数。

## 输入格式

多行，每行两个整数 $x$、$y$，直到文件结束（EOF）。保证 $x<y$。

## 输出格式

每组输出一行：如果区间内所有表达式的值都是素数，输出 `OK`，否则输出 `Sorry`。

## 说明

这个表达式在 $n=0$ 到 $39$ 时都是素数，但 $n=40$ 时等于 $41^2$，并不是素数。
""",
    "solution": r"""
#include <stdio.h>

static int is_prime(long long v) {
    if (v < 2) return 0;
    if (v % 2 == 0) return v == 2;
    for (long long d = 3; d * d <= v; d += 2) {
        if (v % d == 0) return 0;
    }
    return 1;
}

int main(void) {
    int x, y;
    while (scanf("%d %d", &x, &y) == 2) {
        int ok = 1;
        for (int n = x; n <= y; n++) {
            long long v = 1LL * n * n + n + 41;
            if (!is_prime(v)) {
                ok = 0;
                break;
            }
        }
        puts(ok ? "OK" : "Sorry");
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(rng, n):
    parts = []
    for _ in range(n):
        a = rng.randint(-39, 49)
        b = rng.randint(a + 1, 50)
        parts.append("%d %d\n" % (a, b))
    return "".join(parts)


def generate():
    rng = random.Random(408)
    cases = []
    cases.append(("样例", "0 39\n40 41\n"))
    cases.append(("全素数", "0 39\n"))
    cases.append(("出现合数", "40 50\n"))
    cases.append(("负区间", "-39 -1\n"))
    for _ in range(3):
        cases.append(("随机 20 组", block(rng, 20)))
    cases.append(("随机 100 组", block(rng, 100)))
    cases.append(("边界 -39 到 50", "-39 50\n"))
    cases.append(("跨越 40", "38 42\n"))
    return cases
""",
    "brute": r"""
def is_prime(v):
    if v < 2:
        return False
    d = 2
    while d * d <= v:
        if v % d == 0:
            return False
        d += 1
    return True


def solve(text):
    out = []
    for line in text.strip().split("\n"):
        x, y = map(int, line.split())
        ok = all(is_prime(n * n + n + 41) for n in range(x, y + 1))
        out.append("OK" if ok else "Sorry")
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A09
A09 = {
    "chapter": "acm",
    "slug": "a09-even-average",
    "order": 9,
    "title": "偶数求和",
    "difficulty": 2,
    "tags": ["多组数据", "分组", "平均值"],
    "summary": "把 2,4,6…每 m 个分成一组，输出各组平均值。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 100`，`1 <= m <= 100`",
        "数列为 `2, 4, 6, ..., 2n`",
        "每 `m` 个连续项为一组，最后一组可能不足 `m` 个",
        "数据组数不超过 `1000`，读到 EOF 为止",
        "每组平均值一定是整数",
    ],
    "out_of_scope": [
        "不需要输出组数",
        "不需要保留小数",
        "最后一组按实际元素个数求平均",
    ],
    "hints": [
        "第 i 项是 `2*i`（i 从 1 开始）",
        "按 `start = 1, 1+m, 1+2m, ...` 分组，注意最后一组右端点取 `min(n, start+m-1)`",
        "平均值用整数除法即可，和一定是元素个数 × 中间项",
    ],
    "scales": ["样例（n=3, m=2）", "单个数与整组", "最后一组不足 m", "随机 50–500 组", "1000 组与 n=100"],
    "samples": [{"input": "3 2\n", "output": "3 6\n"}],
    "statement": r"""
## 题目描述

数列为 $2,4,6,\dots,2n$。把数列从左到右每 $m$ 个分成一组，最后一组可能不足 $m$ 个。求每一组的平均值。

## 输入格式

多行，每行两个整数 $n$、$m$，直到文件结束（EOF）。

## 输出格式

每组输出一行，按顺序输出各组的平均值，整数之间用空格分隔。

## 说明

例如 $n=3$、$m=2$ 时，数列为 $2,4,6$，分为 $(2,4)$ 和 $(6)$ 两组，平均值为 $3$ 和 $6$。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    int n, m;
    while (scanf("%d %d", &n, &m) == 2) {
        int first = 1;
        for (int start = 1; start <= n; start += m) {
            int end = start + m - 1;
            if (end > n) end = n;
            int count = end - start + 1;
            int sum = 0;
            for (int i = start; i <= end; i++) {
                sum += 2 * i;
            }
            printf("%s%d", first ? "" : " ", sum / count);
            first = 0;
        }
        putchar('\n');
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(rng, n):
    return "".join("%d %d\n" % (rng.randint(1, 100), rng.randint(1, 100))
                   for _ in range(n))


def generate():
    rng = random.Random(409)
    cases = []
    cases.append(("样例", "3 2\n"))
    cases.append(("n = m = 1", "1 1\n"))
    cases.append(("一组", "5 5\n"))
    cases.append(("m > n", "3 100\n"))
    for _ in range(3):
        cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("随机 500 组", block(rng, 500)))
    cases.append(("n = m = 100", "100 100\n"))
    cases.append(("1000 组", block(rng, 1000)))
    return cases
""",
    "brute": r"""
def solve(text):
    out = []
    for line in text.strip().split("\n"):
        n, m = map(int, line.split())
        nums = [2 * i for i in range(1, n + 1)]
        groups = []
        for start in range(0, n, m):
            part = nums[start:start + m]
            groups.append(str(sum(part) // len(part)))
        out.append(" ".join(groups))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A10
A10 = {
    "chapter": "acm",
    "slug": "a10-digit-count",
    "order": 10,
    "title": "字符串统计",
    "difficulty": 1,
    "tags": ["多组数据", "字符串", "字符统计"],
    "summary": "统计每行字符串中数字字符的个数，练习整行读入。",
    "time_limit_ms": 1000,
    "constraints": [
        "每行一个不含空格的字符串，长度在 `1` 到 `1000` 之间",
        "行数在 `1` 到 `1000` 之间，读到 EOF 为止",
        "只统计 `0`–`9` 这十个数字字符",
    ],
    "out_of_scope": [
        "不会出现空行",
        "字符串中不含空格",
        "不需要区分数字字符与数值",
    ],
    "hints": [
        "用 `fgets` 读整行，比 `scanf(\"%s\")` 更稳妥",
        "判断 `'0' <= c && c <= '9'`，或用 `isdigit((unsigned char)c)`",
        "读到 EOF 时 `fgets` 返回 `NULL`，循环条件直接写 `while (fgets(...))`",
    ],
    "scales": ["样例（字母+数字）", "无数字与全数字", "标点混合", "随机 100–500 行", "1000 行与长字符串"],
    "samples": [{"input": "abc123\n", "output": "3\n"}],
    "statement": r"""
## 题目描述

统计每行字符串中数字字符的个数。

## 输入格式

多行，每行一个不含空格的字符串，直到文件结束（EOF）。

## 输出格式

每行输出该字符串中数字字符的个数。

## 说明

数字字符指 `0` 到 `9`。字符串长度不超过 1000。
""",
    "solution": r"""
#include <stdio.h>
#include <ctype.h>

int main(void) {
    char buf[1005];
    while (fgets(buf, sizeof buf, stdin) != NULL) {
        int count = 0;
        for (const char *p = buf; *p != '\0' && *p != '\n' && *p != '\r'; p++) {
            if (isdigit((unsigned char)*p)) count++;
        }
        printf("%d\n", count);
    }
    return 0;
}
""",
    "gen": r"""
import random
import string


def line(rng, max_len=40):
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{};:,.<>?"
    return "".join(rng.choice(alphabet) for _ in range(rng.randint(1, max_len))) + "\n"


def block(rng, n, max_len=40):
    return "".join(line(rng, max_len) for _ in range(n))


def generate():
    rng = random.Random(410)
    cases = []
    cases.append(("样例", "abc123\n"))
    cases.append(("无数字", "abcdef\n!@#$\n"))
    cases.append(("全数字", "1234567890\n0000\n"))
    cases.append(("标点混合", "a1!b2?c3\nx9-y8_z7\n"))
    for _ in range(3):
        cases.append(("随机 100 行", block(rng, 100)))
    cases.append(("500 行", block(rng, 500)))
    cases.append(("1000 行", block(rng, 1000)))
    cases.append(("1000 字符的长行", (("ab12" * 250) + "\n")))
    return cases
""",
    "brute": r"""
def solve(text):
    out = []
    for line in text.split("\n"):
        if line == "":
            continue
        out.append(str(sum(ch.isdigit() and ch.isascii() for ch in line)))
    return "\n".join(out) + "\n"
""",
}

PROBLEMS = [A01, A02, A03, A04, A05, A06, A07, A08, A09, A10]

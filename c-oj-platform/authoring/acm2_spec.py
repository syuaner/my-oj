"""ACM 经典续篇（a11–a15）：排序、进制、杨辉三角、快速幂、错排。"""

# ---------------------------------------------------------------- A11
A11 = {
    "chapter": "acm",
    "slug": "a11-abs-sort",
    "order": 11,
    "title": "绝对值排序",
    "difficulty": 2,
    "tags": ["多组数据", "排序", "绝对值"],
    "summary": "按绝对值从大到小排序；绝对值相同的按数值从大到小。",
    "time_limit_ms": 1000,
    "constraints": [
        "多组数据，每组先给整数 `n`，`n = 0` 表示输入结束",
        "`1 <= n <= 100`，`-10000 <= a[i] <= 10000`",
        "组数不超过 `100`",
        "按绝对值降序；绝对值相同时按数值降序",
    ],
    "out_of_scope": [
        "不会出现 n < 0",
        "结束标记 0 不属于任何一组",
        "不需要去重",
    ],
    "hints": [
        "比较函数里先比 `abs(a)` 与 `abs(b)`，降序写 `abs(b) - abs(a)`",
        "绝对值相等时再比原值：`b - a`",
        "注意 `abs(INT_MIN)` 会溢出，但本题范围很小，不会遇到",
    ],
    "scales": ["样例（2 组）", "n = 1 与绝对值相同", "含 0 与负数", "随机 20 组", "100 组 × n = 100 与边界值"],
    "samples": [
        {"input": "3 -1 -2 3\n4 1 -1 2 -2\n0\n",
         "output": "3 -2 -1\n2 -2 1 -1\n"},
    ],
    "statement": r"""
## 题目描述

每组给出 $n$ 个整数，按绝对值从大到小排序后输出。绝对值相同的数，按数值从大到小排列。

## 输入格式

多组数据，读到 `n = 0` 为止。每组先给出整数 $n$，随后给出 $n$ 个整数。

## 输出格式

每组输出一行，为排序后的数列，用空格分隔。

## 说明

例如 $-2$ 和 $2$ 的绝对值相同，输出时 $2$ 在 $-2$ 前面。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

static int cmp(const void *pa, const void *pb) {
    int a = *(const int *)pa;
    int b = *(const int *)pb;
    int aa = a < 0 ? -a : a;
    int ab = b < 0 ? -b : b;
    if (aa != ab) return ab - aa;
    return b - a;
}

int main(void) {
    int n;
    while (scanf("%d", &n) == 1 && n != 0) {
        int a[105];
        for (int i = 0; i < n; i++) scanf("%d", &a[i]);
        qsort(a, (size_t)n, sizeof(int), cmp);
        for (int i = 0; i < n; i++) {
            printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
        }
    }
    return 0;
}
""",
    "gen": r"""
import random


def group(rng, n):
    vals = [rng.randint(-10000, 10000) for _ in range(n)]
    return "%d %s\n" % (n, " ".join(map(str, vals)))


def block(rng, groups):
    parts = [group(rng, rng.randint(1, 100)) for _ in range(groups)]
    parts.append("0\n")
    return "".join(parts)


def generate():
    rng = random.Random(411)
    cases = []
    cases.append(("样例", "3 -1 -2 3\n4 1 -1 2 -2\n0\n"))
    cases.append(("n = 1", "1 -7\n0\n"))
    cases.append(("绝对值相同", "4 5 -5 3 -3\n0\n"))
    cases.append(("含 0 与负数", "5 0 -1 1 -10000 10000\n0\n"))
    for _ in range(3):
        cases.append(("随机 20 组", block(rng, 20)))
    cases.append(("100 组", block(rng, 100)))
    cases.append(("100 组 × n = 100", block(rng, 100)))
    cases.append(("边界值", "6 -10000 10000 -9999 9999 0 0\n0\n"))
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
        vals = [int(x) for x in tokens[pos:pos + n]]
        pos += n
        vals.sort(key=lambda x: (-abs(x), -x))
        out.append(" ".join(map(str, vals)))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A12
A12 = {
    "chapter": "acm",
    "slug": "a12-base-convert",
    "order": 12,
    "title": "进制转换",
    "difficulty": 2,
    "tags": ["多组数据", "进制", "字符串"],
    "summary": "把十进制整数转换成 2–16 进制，练习取余与逆序输出。",
    "time_limit_ms": 1000,
    "constraints": [
        "`2 <= r <= 16`",
        "`-10^9 <= n <= 10^9`",
        "多组数据，每行两个整数 `n`、`r`，读到 EOF 为止",
        "10 以上的数字用大写 `A`–`F` 表示",
    ],
    "out_of_scope": [
        "不需要处理小数",
        "0 输出 `0`",
        "负数保留负号，转换其绝对值",
    ],
    "hints": [
        "不断 `n % r` 取当前最低位，再 `n /= r`，最后逆序输出",
        "用字符数组 `\"0123456789ABCDEF\"` 做映射",
        "先处理符号：负数输出 `-`，然后按正数转换",
    ],
    "scales": ["样例（2、16 进制）", "0、1 与负数", "2、8、10 进制", "随机 50 组", "500 组与 ±10^9 边界"],
    "samples": [
        {"input": "10 2\n-10 16\n", "output": "1010\n-A\n"},
    ],
    "statement": r"""
## 题目描述

把十进制整数 $n$ 转换成 $r$ 进制输出。

## 输入格式

多行，每行两个整数 $n$、$r$，直到文件结束（EOF）。

## 输出格式

每组输出一行，表示转换结果。10 以上的数字用大写字母 `A`–`F`。

## 说明

负数的结果保留负号，例如 $-10$ 的十六进制是 `-A`；$0$ 的任意进制结果都是 `0`。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    long long n;
    int r;
    while (scanf("%lld %d", &n, &r) == 2) {
        const char digits[] = "0123456789ABCDEF";
        char buf[80];
        int len = 0;
        int negative = n < 0;
        unsigned long long v = negative ? (unsigned long long)(-n) : (unsigned long long)n;
        if (v == 0) {
            buf[len++] = '0';
        }
        while (v > 0) {
            buf[len++] = digits[v % (unsigned long long)r];
            v /= (unsigned long long)r;
        }
        if (negative) putchar('-');
        for (int i = len - 1; i >= 0; i--) putchar(buf[i]);
        putchar('\n');
    }
    return 0;
}
""",
    "gen": r"""
import random


def line(n, r):
    return "%d %d\n" % (n, r)


def generate():
    rng = random.Random(412)
    cases = []
    cases.append(("样例", "10 2\n-10 16\n"))
    cases.append(("0 与 1", "0 2\n1 2\n1 16\n"))
    cases.append(("负数", "-1 8\n-255 16\n-1000000000 2\n"))
    cases.append(("二进制", "255 2\n1024 2\n"))
    cases.append(("十六进制", "3735928559 16\n-48879 16\n"))
    for _ in range(3):
        lines = []
        for _ in range(20):
            lines.append(line(rng.randint(-100000, 100000), rng.randint(2, 16)))
        cases.append(("随机 20 组", "".join(lines)))
    cases.append(("随机 500 组", "".join(
        line(rng.randint(-10 ** 9, 10 ** 9), rng.randint(2, 16)) for _ in range(500))))
    cases.append(("边界值", "1000000000 2\n-1000000000 16\n999999999 7\n"))
    return cases
""",
    "brute": r"""
def convert(n, r):
    digits = "0123456789ABCDEF"
    if n == 0:
        return "0"
    sign = "-" if n < 0 else ""
    n = abs(n)
    out = []
    while n:
        out.append(digits[n % r])
        n //= r
    return sign + "".join(reversed(out))


def solve(text):
    out = []
    for line in text.strip().split("\n"):
        n, r = map(int, line.split())
        out.append(convert(n, r))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A13
A13 = {
    "chapter": "acm",
    "slug": "a13-pascal-triangle",
    "order": 13,
    "title": "杨辉三角",
    "difficulty": 2,
    "tags": ["多组数据", "递推", "二维数组"],
    "summary": "输出杨辉三角的前 n 行，练习递推关系与格式化输出。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 30`",
        "多组数据，每行一个整数 `n`，读到 EOF 为止",
        "数值最大不超过 `C(29,14) = 77558760`，用 `int` 即可",
    ],
    "out_of_scope": [
        "不需要输出三角形两侧的空格对齐",
        "组与组之间不需要空行",
        "每行末尾不要多余空格（本站比对通常不敏感）",
    ],
    "hints": [
        "`a[i][0] = a[i][i] = 1`，其余 `a[i][j] = a[i-1][j-1] + a[i-1][j]`",
        "从第 0 行开始递推，输出时按行输出",
        "每行数字之间一个空格",
    ],
    "scales": ["样例（n = 3）", "n = 1 与 n = 2", "n = 5–10", "随机 10 组", "n = 30 与多组"],
    "samples": [
        {"input": "3\n", "output": "1\n1 1\n1 2 1\n"},
    ],
    "statement": r"""
## 题目描述

输出杨辉三角的前 $n$ 行。

杨辉三角的边界都是 $1$，中间的每个数等于它上方两数之和：

$$a_{i,j}=a_{i-1,j-1}+a_{i-1,j}$$

## 输入格式

多行，每行一个整数 $n$，直到文件结束（EOF）。

## 输出格式

每组输出 $n$ 行，第 $i$ 行有 $i$ 个整数，用空格分隔。组与组之间不输出空行。

## 说明

杨辉三角第 1 行为 `1`，第 2 行为 `1 1`，第 3 行为 `1 2 1`，依此类推。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    int n;
    while (scanf("%d", &n) == 1) {
        int a[31][31] = {0};
        for (int i = 0; i < n; i++) {
            a[i][0] = 1;
            a[i][i] = 1;
            for (int j = 1; j < i; j++) {
                a[i][j] = a[i - 1][j - 1] + a[i - 1][j];
            }
        }
        for (int i = 0; i < n; i++) {
            for (int j = 0; j <= i; j++) {
                printf("%d%c", a[i][j], j == i ? '\n' : ' ');
            }
        }
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(rng, groups):
    return "".join("%d\n" % rng.randint(1, 30) for _ in range(groups))


def generate():
    rng = random.Random(413)
    cases = []
    cases.append(("样例", "3\n"))
    cases.append(("n = 1", "1\n"))
    cases.append(("n = 2", "2\n"))
    cases.append(("n = 5", "5\n"))
    for _ in range(3):
        cases.append(("随机 10 组", block(rng, 10)))
    cases.append(("随机 20 组", block(rng, 20)))
    cases.append(("n = 30", "30\n"))
    cases.append(("多组大 n", "30\n29\n28\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    out = []
    for line in text.strip().split("\n"):
        n = int(line)
        rows = [[1]]
        for i in range(1, n):
            prev = rows[-1]
            cur = [1]
            for j in range(1, i):
                cur.append(prev[j - 1] + prev[j])
            cur.append(1)
            rows.append(cur)
        for row in rows:
            out.append(" ".join(map(str, row)))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A14
A14 = {
    "chapter": "acm",
    "slug": "a14-mod-power",
    "order": 14,
    "title": "人见人爱 A^B",
    "difficulty": 3,
    "tags": ["多组数据", "快速幂", "取模"],
    "summary": "求 A 的 B 次方的最后三位数字，用快速幂避免溢出。",
    "time_limit_ms": 1000,
    "constraints": [
        "`0 <= A, B <= 10000`",
        "多组数据，每行 `A B`，`0 0` 表示输入结束",
        "输出 $A^B \\bmod 1000$ 的值（最后三位数字，不补前导零）",
        "结束标记 `0 0` 之前至少有一组数据",
    ],
    "out_of_scope": [
        "0^0 不会出现（它正好是结束标记）",
        "不需要输出完整幂值",
        "结果 0 直接输出 `0`",
    ],
    "hints": [
        "每乘一次就 `% 1000`，这样中间结果始终很小",
        "快速幂：`b` 为奇数时乘入答案，`b` 每次右移一位，底数平方",
        "`B` 最大 10000，即使朴素循环乘法也能过，但建议写快速幂",
    ],
    "scales": ["样例（2 组）", "0 与 1 的幂", "普通幂", "随机 50 组", "500 组与 A = B = 10000"],
    "samples": [
        {"input": "2 3\n3 4\n0 0\n", "output": "8\n81\n"},
    ],
    "statement": r"""
## 题目描述

求 $A^B$ 的最后三位数字，即 $A^B \bmod 1000$。

## 输入格式

多行，每行两个整数 $A$、$B$；当 $A=B=0$ 时输入结束。

## 输出格式

每组输出一行，表示 $A^B \bmod 1000$（不要补前导零）。

## 说明

例如 $2^3=8$，输出 `8`；$10^{10}=10000000000$，最后三位是 `0`。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    int a, b;
    while (scanf("%d %d", &a, &b) == 2) {
        if (a == 0 && b == 0) break;
        long long base = a % 1000;
        long long result = 1;
        int exp = b;
        while (exp > 0) {
            if (exp & 1) result = result * base % 1000;
            base = base * base % 1000;
            exp >>= 1;
        }
        printf("%lld\n", result);
    }
    return 0;
}
""",
    "gen": r"""
import random


def group(a, b):
    return "%d %d\n" % (a, b)


def block(rng, groups):
    parts = [group(rng.randint(0, 10000), rng.randint(0, 10000)) for _ in range(groups)]
    parts.append("0 0\n")
    return "".join(parts)


def generate():
    rng = random.Random(414)
    cases = []
    cases.append(("样例", "2 3\n3 4\n0 0\n"))
    cases.append(("0 与 1", "0 5\n1 10000\n5 0\n0 0\n"))
    cases.append(("普通幂", "2 10\n7 3\n12 4\n0 0\n"))
    for _ in range(3):
        cases.append(("随机 50 组", block(rng, 50)))
    cases.append(("500 组", block(rng, 500)))
    cases.append(("500 组 × 大数", block(rng, 500)))
    cases.append(("大指数", "2 10000\n7 9999\n0 0\n"))
    cases.append(("边界值", "10000 10000\n9999 9999\n1000 1000\n0 0\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    out = []
    for line in text.strip().split("\n"):
        a, b = map(int, line.split())
        if a == 0 and b == 0:
            break
        out.append(str(pow(a, b, 1000)))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A15
A15 = {
    "chapter": "acm",
    "slug": "a15-derangement",
    "order": 15,
    "title": "错排问题",
    "difficulty": 3,
    "tags": ["多组数据", "递推", "组合数学"],
    "summary": "n 个信封全部装错的情况数，经典错排递推。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 20`",
        "多组数据，每行一个整数 `n`，读到 EOF 为止",
        "答案用 `long long` 保存，`D(20) = 895014631192902121`",
    ],
    "out_of_scope": [
        "不需要输出错排方案",
        "n = 0 不会出现",
        "不需要取模",
    ],
    "hints": [
        "错排递推：$D(n)=(n-1)(D(n-1)+D(n-2))$",
        "初始值 `D(1) = 0`，`D(2) = 1`",
        "可以预处理到 20，也可以每组现算",
    ],
    "scales": ["样例（n = 2、3）", "n = 1 与 n = 4", "小 n 随机", "随机 50 组", "n = 20 与多组"],
    "samples": [
        {"input": "2\n3\n", "output": "1\n2\n"},
    ],
    "statement": r"""
## 题目描述

有 $n$ 个信封和 $n$ 封信，每封信都装错了信封。求所有可能的装法数量。

## 输入格式

多行，每行一个整数 $n$，直到文件结束（EOF）。

## 输出格式

每组输出一行，表示 $n$ 个元素的错排数。

## 说明

错排数满足

$$D(n)=(n-1)(D(n-1)+D(n-2))$$

其中 $D(1)=0$，$D(2)=1$。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    long long d[25];
    d[1] = 0;
    d[2] = 1;
    for (int i = 3; i <= 20; i++) {
        d[i] = (long long)(i - 1) * (d[i - 1] + d[i - 2]);
    }
    int n;
    while (scanf("%d", &n) == 1) {
        printf("%lld\n", d[n]);
    }
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(415)
    cases = []
    cases.append(("样例", "2\n3\n"))
    cases.append(("n = 1", "1\n"))
    cases.append(("n = 4", "4\n"))
    cases.append(("小 n", "5\n6\n7\n8\n"))
    for _ in range(3):
        cases.append(("随机 10 组", "".join("%d\n" % rng.randint(1, 20) for _ in range(10))))
    cases.append(("随机 50 组", "".join("%d\n" % rng.randint(1, 20) for _ in range(50))))
    cases.append(("n = 20", "20\n"))
    cases.append(("多组边界", "19\n20\n18\n17\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    d = [0] * 25
    d[1] = 0
    d[2] = 1
    for i in range(3, 21):
        d[i] = (i - 1) * (d[i - 1] + d[i - 2])
    out = []
    for line in text.strip().split("\n"):
        out.append(str(d[int(line)]))
    return "\n".join(out) + "\n"
""",
}

PROBLEMS = [A11, A12, A13, A14, A15]

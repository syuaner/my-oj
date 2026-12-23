"""ACM 经典续篇（a16–a20）：最大子段和、汉诺塔 III、数塔、LCS、大数加法。"""

# ---------------------------------------------------------------- A16
A16 = {
    "chapter": "acm",
    "slug": "a16-max-subarray",
    "order": 16,
    "title": "最大子段和",
    "difficulty": 4,
    "tags": ["多组数据", "动态规划", "最大子段和"],
    "summary": "求连续子段的最大和及其起止位置，经典 Kadane 算法。",
    "time_limit_ms": 1500,
    "constraints": [
        "第一行是数据组数 `T`（`1 <= T <= 20`）",
        "每组先给 `n`（`1 <= n <= 100000`），随后 `n` 个整数",
        "`-1000 <= a[i] <= 1000`",
        "输出 `Case k: 最大和 起始下标 结束下标`，下标从 1 开始",
        "最大和相同时取起始下标最小的；起始下标也相同时取结束下标最小的",
    ],
    "out_of_scope": [
        "子段不能为空，至少包含一个数",
        "全为负数时答案是最大的那个单元素",
        "不需要输出子段本身",
    ],
    "hints": [
        "维护当前子段和 `cur`：若 `cur < 0`，从当前元素重新开始",
        "只有当 `cur > best` 时才更新答案，这样并列时保留更早的区间",
        "用 `long long` 累加；初始化 `best` 为负无穷",
    ],
    "scales": ["样例（2 组）", "n = 1 与全负数", "全 0 与全正数", "随机 T = 5、n = 20", "T = 2、n = 100000"],
    "samples": [
        {"input": "2\n5 6 -1 5 4 -7\n7 0 6 -1 1 -6 7 -5\n",
         "output": "Case 1: 14 1 4\nCase 2: 7 1 6\n"},
    ],
    "statement": r"""
## 题目描述

给定一个长度为 $n$ 的整数序列，求它的一个连续子段，使子段和最大，并输出这个和以及子段的起止下标。

## 输入格式

第一行一个整数 $T$，表示数据组数。

每组先给出整数 $n$，随后给出 $n$ 个整数。

## 输出格式

每组输出一行：`Case k: 最大和 起始下标 结束下标`，下标从 1 开始，`k` 从 1 开始。

## 说明

最大和相同时，取起始下标最小的方案；若仍相同，取结束下标最小的方案。

例如序列 `0 6 -1 1 -6 7 -5` 中，`0+6-1+1-6+7=7`（下标 1 到 6）和单独的 `7`（下标 6）都和最大，取起始下标更小的 `1 6`。
""",
    "solution": r"""
#include <stdio.h>
#include <limits.h>

int main(void) {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    for (int tc = 1; tc <= T; tc++) {
        int n;
        if (scanf("%d", &n) != 1) return 0;
        long long cur = 0, best = LLONG_MIN;
        int start = 1, best_l = 1, best_r = 1;
        for (int i = 1; i <= n; i++) {
            long long x;
            if (scanf("%lld", &x) != 1) return 0;
            if (cur < 0) {
                cur = x;
                start = i;
            } else {
                cur += x;
            }
            if (cur > best) {
                best = cur;
                best_l = start;
                best_r = i;
            }
        }
        printf("Case %d: %lld %d %d\n", tc, best, best_l, best_r);
    }
    return 0;
}
""",
    "gen": r"""
import random


def case(vals):
    return "%d %s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(416)
    cases = []
    cases.append(("样例", "2\n5 6 -1 5 4 -7\n7 0 6 -1 1 -6 7 -5\n"))
    cases.append(("n = 1", "1\n1 -5\n"))
    cases.append(("全负数", "1\n10 -5 -2 -8 -1 -9 -3 -7 -4 -6 -10\n"))
    cases.append(("全 0", "1\n20 " + " ".join(["0"] * 20) + "\n"))
    cases.append(("全正数", "1\n10 " + " ".join(map(str, range(1, 11))) + "\n"))
    for _ in range(3):
        parts = ["5\n"]
        for _ in range(5):
            parts.append(case([rng.randint(-20, 20) for _ in range(20)]))
        cases.append(("随机 5 组", "".join(parts)))
    parts = ["10\n"]
    for _ in range(10):
        parts.append(case([rng.randint(-1000, 1000) for _ in range(1000)]))
    cases.append(("10 组 × n = 1000", "".join(parts)))
    parts = ["2\n"]
    parts.append(case([rng.randint(-1000, 1000) for _ in range(100000)]))
    parts.append(case([rng.randint(-1000, 1000) for _ in range(100000)]))
    cases.append(("2 组 × n = 100000", "".join(parts)))
    return cases
""",
    "brute": r"""
def solve(text):
    tokens = text.split()
    pos = 0
    T = int(tokens[pos]); pos += 1
    out = []
    for tc in range(1, T + 1):
        n = int(tokens[pos]); pos += 1
        vals = [int(x) for x in tokens[pos:pos + n]]
        pos += n
        best = None
        best_l = best_r = 0
        cur = 0
        start = 1
        for i, x in enumerate(vals, 1):
            if cur < 0:
                cur = x
                start = i
            else:
                cur += x
            if best is None or cur > best:
                best = cur
                best_l, best_r = start, i
        out.append("Case %d: %d %d %d" % (tc, best, best_l, best_r))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A17
A17 = {
    "chapter": "acm",
    "slug": "a17-hanoi-iii",
    "order": 17,
    "title": "汉诺塔 III",
    "difficulty": 4,
    "tags": ["多组数据", "递推", "汉诺塔"],
    "summary": "禁止在两端的柱子之间直接移动，求 n 个盘子的最少移动次数。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 35`",
        "多组数据，每行一个整数 `n`，读到 EOF 为止",
        "答案用 `long long` 保存，`f(35) = 50031545098999706`",
    ],
    "out_of_scope": [
        "不需要输出移动步骤",
        "不涉及其他的移动限制",
        "每组只有一个整数 n",
    ],
    "hints": [
        "把 n 个盘从 A 移到 C，必须先借助 B：先把上面 n−1 个移到 C，最大的移到 B，再把 n−1 个移回 A，最大的移到 C，最后把 n−1 个移到 C",
        "由此得到 $f(n)=3f(n-1)+2$，且 $f(1)=2$",
        "闭式解是 $f(n)=3^n-1$；用递推就不会溢出",
    ],
    "scales": ["样例（n = 1、2、3）", "n = 1 与 n = 4", "小 n 随机", "随机 50 组", "n = 35 与多组"],
    "samples": [
        {"input": "1\n2\n3\n", "output": "2\n8\n26\n"},
    ],
    "statement": r"""
## 题目描述

有三根柱子 A、B、C，$n$ 个大小不同的盘子从 A 开始，按小盘在大盘上面的顺序叠放。

目标是把所有盘子移动到 C，规则如下：

1. 每次只能移动一个盘子；
2. 任何时候大盘不能压在小盘上；
3. **不能直接在 A 与 C 之间移动**，从 A 到 C 或从 C 到 A 都必须先经过 B。

求最少移动次数。

## 输入格式

多行，每行一个整数 $n$，直到文件结束（EOF）。

## 输出格式

每组输出一行，表示最少移动次数。

## 说明

$n=1$ 时，需要 A→B、B→C，共 2 次；$n=2$ 时为 8 次。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    long long f[40];
    f[1] = 2;
    for (int i = 2; i <= 35; i++) {
        f[i] = 3 * f[i - 1] + 2;
    }
    int n;
    while (scanf("%d", &n) == 1) {
        printf("%lld\n", f[n]);
    }
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(417)
    cases = []
    cases.append(("样例", "1\n2\n3\n"))
    cases.append(("n = 4", "4\n"))
    cases.append(("小 n", "5\n6\n7\n8\n"))
    for _ in range(3):
        cases.append(("随机 10 组", "".join("%d\n" % rng.randint(1, 35) for _ in range(10))))
    cases.append(("随机 50 组", "".join("%d\n" % rng.randint(1, 35) for _ in range(50))))
    cases.append(("n = 20", "20\n"))
    cases.append(("n = 35", "35\n"))
    cases.append(("多组边界", "33\n34\n35\n1\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    f = [0] * 40
    f[1] = 2
    for i in range(2, 36):
        f[i] = 3 * f[i - 1] + 2
    out = []
    for line in text.strip().split("\n"):
        out.append(str(f[int(line)]))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A18
A18 = {
    "chapter": "acm",
    "slug": "a18-number-tower",
    "order": 18,
    "title": "数塔",
    "difficulty": 4,
    "tags": ["多组数据", "动态规划", "数字三角形"],
    "summary": "从数塔顶端走到底部，每次只能走向正下方或右下方，求最大路径和。",
    "time_limit_ms": 1000,
    "constraints": [
        "第一行是数据组数 `T`（`1 <= T <= 10`）",
        "每组先给 `n`（`1 <= n <= 100`），随后 `n` 行，第 `i` 行有 `i` 个整数",
        "`0 <= a[i][j] <= 99`",
        "从顶端出发，每次只能走向下一行的同列或下一列",
    ],
    "out_of_scope": [
        "不需要输出路径",
        "不需要考虑负数",
        "每组输出一个整数，不要求 Case 前缀",
    ],
    "hints": [
        "从下往上递推：`dp[i][j] = a[i][j] + max(dp[i+1][j], dp[i+1][j+1])`",
        "最后 `dp[1][1]` 就是答案",
        "也可以用一个一维数组原地更新",
    ],
    "scales": ["样例（5 层）", "n = 1 与 n = 2", "随机 5 组 n ≤ 10", "T = 10、n = 20", "n = 100 与全 0 / 全 99"],
    "samples": [
        {"input": "1\n5\n7\n3 8\n8 1 0\n2 7 4 4\n4 5 2 6 5\n",
         "output": "30\n"},
    ],
    "statement": r"""
## 题目描述

有一个 $n$ 层的数塔，第 $i$ 层有 $i$ 个整数。从塔顶出发，每次可以走向下一层的正下方或右下方，一直走到最底层。

求经过的数字之和的最大值。

## 输入格式

第一行一个整数 $T$，表示数据组数。

每组先给出层数 $n$，随后 $n$ 行，第 $i$ 行有 $i$ 个整数。

## 输出格式

每组输出一行，表示最大路径和。

## 说明

状态转移为

$$dp_{i,j}=a_{i,j}+\max(dp_{i+1,j},dp_{i+1,j+1})$$
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    while (T--) {
        int n;
        if (scanf("%d", &n) != 1) return 0;
        int a[105][105];
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) {
                scanf("%d", &a[i][j]);
            }
        }
        for (int i = n - 1; i >= 1; i--) {
            for (int j = 1; j <= i; j++) {
                int best = a[i + 1][j] > a[i + 1][j + 1] ? a[i + 1][j] : a[i + 1][j + 1];
                a[i][j] += best;
            }
        }
        printf("%d\n", a[1][1]);
    }
    return 0;
}
""",
    "gen": r"""
import random


def triangle(rng, n, lo=0, hi=99):
    parts = [str(n)]
    for i in range(1, n + 1):
        parts.append(" ".join(str(rng.randint(lo, hi)) for _ in range(i)))
    return "\n".join(parts) + "\n"


def generate():
    rng = random.Random(418)
    cases = []
    cases.append(("样例", "1\n5\n7\n3 8\n8 1 0\n2 7 4 4\n4 5 2 6 5\n"))
    cases.append(("n = 1", "1\n1\n42\n"))
    cases.append(("n = 2", "1\n2\n9\n1 2\n"))
    parts = ["5\n"]
    for _ in range(5):
        parts.append(triangle(rng, rng.randint(3, 10)))
    cases.append(("随机 5 组", "".join(parts)))
    parts = ["10\n"]
    for _ in range(10):
        parts.append(triangle(rng, 20))
    cases.append(("T = 10、n = 20", "".join(parts)))
    cases.append(("n = 50 随机", "1\n" + triangle(rng, 50)))
    cases.append(("T = 3、n = 100", "3\n" + triangle(rng, 100) + triangle(rng, 100) + triangle(rng, 100)))
    cases.append(("n = 100 随机", "1\n" + triangle(rng, 100)))
    cases.append(("n = 100 全 99", "1\n" + triangle(rng, 100, 99, 99)))
    cases.append(("n = 100 全 0", "1\n" + triangle(rng, 100, 0, 0)))
    return cases
""",
    "brute": r"""
def solve(text):
    tokens = text.split()
    pos = 0
    T = int(tokens[pos]); pos += 1
    out = []
    for _ in range(T):
        n = int(tokens[pos]); pos += 1
        rows = []
        for i in range(1, n + 1):
            rows.append([int(x) for x in tokens[pos:pos + i]])
            pos += i
        dp = rows[-1][:]
        for i in range(n - 2, -1, -1):
            for j in range(i + 1):
                dp[j] = rows[i][j] + max(dp[j], dp[j + 1])
        out.append(str(dp[0]))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A19
A19 = {
    "chapter": "acm",
    "slug": "a19-lcs",
    "order": 19,
    "title": "最长公共子序列",
    "difficulty": 4,
    "tags": ["多组数据", "动态规划", "字符串"],
    "summary": "求两个字符串的最长公共子序列长度，二维 DP 的经典题。",
    "time_limit_ms": 1500,
    "constraints": [
        "每两行为一组，分别是一个字符串，由小写字母组成",
        "每个字符串长度在 `1` 到 `1000` 之间",
        "读到文件结束（EOF）为止，组数不超过 `50`",
        "公共子序列不要求连续",
    ],
    "out_of_scope": [
        "不需要输出具体子序列",
        "不会出现空字符串",
        "字符串只含小写字母",
    ],
    "hints": [
        "`dp[i][j]` 表示前 i 个字符和前 j 个字符的 LCS 长度",
        "相等时 `dp[i][j] = dp[i-1][j-1] + 1`，否则取 `max(dp[i-1][j], dp[i][j-1])`",
        "1000×1000 用 `int` 需要约 4MB；可以只保留两行滚动数组",
    ],
    "scales": ["样例（4 组）", "单字符与相同字符串", "无公共字符", "随机 20 组", "长度 1000 的多组"],
    "samples": [
        {"input": "abcfbc\nabfcab\nprogramming\ncontest\nabcd\nmnp\n",
         "output": "4\n2\n0\n"},
    ],
    "statement": r"""
## 题目描述

给定两个字符串，求它们的最长公共子序列（LCS）的长度。子序列不要求连续，但字符顺序不能改变。

## 输入格式

每两行为一组，第一行是第一个字符串，第二行是第二个字符串；读到文件结束（EOF）为止。

## 输出格式

每组输出一行，表示最长公共子序列的长度。

## 说明

当 $s_i=t_j$ 时，$dp_{i,j}=dp_{i-1,j-1}+1$；否则 $dp_{i,j}=\max(dp_{i-1,j},dp_{i,j-1})$。
""",
    "solution": r"""
#include <stdio.h>
#include <string.h>

static char a[1005], b[1005];
static int dp[2][1005];

int main(void) {
    while (fgets(a, sizeof a, stdin) != NULL) {
        if (fgets(b, sizeof b, stdin) == NULL) break;
        size_t la = strlen(a);
        size_t lb = strlen(b);
        while (la > 0 && (a[la - 1] == '\n' || a[la - 1] == '\r')) a[--la] = '\0';
        while (lb > 0 && (b[lb - 1] == '\n' || b[lb - 1] == '\r')) b[--lb] = '\0';

        for (size_t j = 0; j <= lb; j++) dp[0][j] = 0;
        int cur = 0;
        for (size_t i = 1; i <= la; i++) {
            int now = cur ^ 1;
            dp[now][0] = 0;
            for (size_t j = 1; j <= lb; j++) {
                if (a[i - 1] == b[j - 1]) {
                    dp[now][j] = dp[cur][j - 1] + 1;
                } else {
                    int x = dp[cur][j];
                    int y = dp[now][j - 1];
                    dp[now][j] = x > y ? x : y;
                }
            }
            cur = now;
        }
        printf("%d\n", dp[cur][lb]);
    }
    return 0;
}
""",
    "gen": r"""
import random
import string


def pair(rng, la, lb):
    a = "".join(rng.choice(string.ascii_lowercase) for _ in range(la))
    b = "".join(rng.choice(string.ascii_lowercase) for _ in range(lb))
    return a + "\n" + b + "\n"


def generate():
    rng = random.Random(419)
    cases = []
    cases.append(("样例", "abcfbc\nabfcab\nprogramming\ncontest\nabcd\nmnp\n"))
    cases.append(("单字符", "a\na\n"))
    cases.append(("相同字符串", "abcdef\nabcdef\n"))
    cases.append(("无公共字符", "abc\nxyz\n"))
    for _ in range(3):
        parts = []
        for _ in range(10):
            parts.append(pair(rng, rng.randint(1, 30), rng.randint(1, 30)))
        cases.append(("随机 10 组", "".join(parts)))
    parts = []
    for _ in range(50):
        parts.append(pair(rng, rng.randint(1, 50), rng.randint(1, 50)))
    cases.append(("50 组短串", "".join(parts)))
    cases.append(("长度 1000（相同）", "".join(["a" * 1000 + "\n"] * 2)))
    parts = [pair(rng, 1000, 1000) for _ in range(5)]
    cases.append(("5 组长度 1000", "".join(parts)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    out = []
    for k in range(0, len(lines), 2):
        a, b = lines[k], lines[k + 1]
        prev = [0] * (len(b) + 1)
        for i in range(1, len(a) + 1):
            cur = [0] * (len(b) + 1)
            for j in range(1, len(b) + 1):
                if a[i - 1] == b[j - 1]:
                    cur[j] = prev[j - 1] + 1
                else:
                    cur[j] = max(prev[j], cur[j - 1])
            prev = cur
        out.append(str(prev[-1]))
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- A20
A20 = {
    "chapter": "acm",
    "slug": "a20-big-add",
    "order": 20,
    "title": "大数加法",
    "difficulty": 4,
    "tags": ["多组数据", "高精度", "字符串"],
    "summary": "两个最多 1000 位的非负整数相加，用字符串模拟竖式加法。",
    "time_limit_ms": 1000,
    "constraints": [
        "第一行是数据组数 `T`（`1 <= T <= 100`）",
        "每组一行两个非负整数，位数不超过 `1000`",
        "没有前导零，除非这个数本身就是 `0`",
        "输出格式为 `Case k:` 换行，然后 `A + B = 和`",
    ],
    "out_of_scope": [
        "不需要处理负数或小数",
        "不需要输出空行",
        "输入数字不会超过 1000 位",
    ],
    "hints": [
        "把两个字符串反转，按位相加并处理进位",
        "结果长度最多为 `max(lenA, lenB) + 1`",
        "逐位处理完后，如果还有进位就补一位",
    ],
    "scales": ["样例（2 组）", "单个数与 0", "进位链", "随机 50 组", "100 组与 1000 位边界"],
    "samples": [
        {"input": "2\n1 2\n112233445566778899 998877665544332211\n",
         "output": "Case 1:\n1 + 2 = 3\nCase 2:\n112233445566778899 + 998877665544332211 = 1111111111111111110\n"},
    ],
    "statement": r"""
## 题目描述

计算两个非负大整数的和。这两个数可能有上千位，超出了任何内置整数类型。

## 输入格式

第一行一个整数 $T$，表示数据组数。

接下来 $T$ 行，每行两个非负整数 $A$、$B$。

## 输出格式

每组输出两行：

```
Case k:
A + B = 和
```

其中 `k` 从 1 开始，`A`、`B` 和结果都按原样输出（结果不含前导零）。

## 说明

请用字符串模拟竖式加法，不要使用 `long long`。
""",
    "solution": r"""
#include <stdio.h>
#include <string.h>

int main(void) {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    char a[1005], b[1005], sum[1006];
    for (int tc = 1; tc <= T; tc++) {
        if (scanf("%1000s %1000s", a, b) != 2) return 0;
        int la = (int)strlen(a), lb = (int)strlen(b);
        int i = la - 1, j = lb - 1, k = 0, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int da = i >= 0 ? a[i--] - '0' : 0;
            int db = j >= 0 ? b[j--] - '0' : 0;
            int v = da + db + carry;
            sum[k++] = (char)('0' + v % 10);
            carry = v / 10;
        }
        sum[k] = '\0';
        printf("Case %d:\n%s + %s = ", tc, a, b);
        for (int p = k - 1; p >= 0; p--) putchar(sum[p]);
        putchar('\n');
    }
    return 0;
}
""",
    "gen": r"""
import random


def rand_num(rng, digits):
    if digits == 1:
        return str(rng.randint(0, 9))
    first = str(rng.randint(1, 9))
    rest = "".join(str(rng.randint(0, 9)) for _ in range(digits - 1))
    return first + rest


def generate():
    rng = random.Random(420)
    cases = []
    cases.append(("样例", "2\n1 2\n112233445566778899 998877665544332211\n"))
    cases.append(("单个数", "2\n0 0\n5 7\n"))
    cases.append(("进位链", "2\n999999999999 1\n123456789 987654321\n"))
    cases.append(("不同长度", "3\n1 1000\n999 1\n12345 67890\n"))
    for _ in range(3):
        parts = ["20\n"]
        for _ in range(20):
            parts.append("%s %s\n" % (rand_num(rng, rng.randint(1, 20)),
                                      rand_num(rng, rng.randint(1, 20))))
        cases.append(("随机 20 组", "".join(parts)))
    parts = ["50\n"]
    for _ in range(50):
        parts.append("%s %s\n" % (rand_num(rng, rng.randint(1, 100)),
                                  rand_num(rng, rng.randint(1, 100))))
    cases.append(("随机 50 组", "".join(parts)))
    parts = ["10\n"]
    for _ in range(10):
        parts.append("%s %s\n" % ("9" * 1000, "1"))
    cases.append(("长度 1000 的进位链", "".join(parts)))
    parts = ["100\n"]
    for _ in range(100):
        parts.append("%s %s\n" % (rand_num(rng, 1000), rand_num(rng, 1000)))
    cases.append(("100 组 × 1000 位", "".join(parts)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    T = int(lines[0])
    out = []
    for k in range(1, T + 1):
        a, b = lines[k].split()
        out.append("Case %d:" % k)
        out.append("%s + %s = %d" % (a, b, int(a) + int(b)))
    return "\n".join(out) + "\n"
""",
}

PROBLEMS = [A16, A17, A18, A19, A20]

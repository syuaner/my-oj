"""指针章节（1-5）：地址、指针参数、指针算术。"""

P01 = {
    "chapter": "pointer",
    "slug": "p01-swap",
    "order": 1,
    "title": "用指针交换两个数",
    "difficulty": 1,
    "tags": ["指针", "函数参数", "解引用"],
    "summary": "写一个 swap(int*, int*) 函数，理解函数内修改实参必须传地址。",
    "time_limit_ms": 1000,
    "constraints": [
        "`-10^9 <= a, b <= 10^9`",
        "两个整数在同一行输入",
    ],
    "out_of_scope": [
        "不需要考虑整数溢出",
        "输入保证是合法整数",
    ],
    "hints": [
        "函数签名写成 `void swap(int *a, int *b)`",
        "交换的是 `*a` 和 `*b`，不是 `a` 和 `b`（交换指针本身不会影响调用者）",
        "调用时传 `&x` 和 `&y`",
    ],
    "scales": ["样例（3 和 5）", "两数相等与一正一负", "小随机整数", "带边界值的数据",
               "±10^9 的极端值"],
    "samples": [{"input": "3 5\n", "output": "5 3\n"}],
    "statement": r"""
## 题目描述

读入两个整数，用指针作为参数的 `swap` 函数交换它们的值，然后输出交换后的结果。

## 输入格式

一行两个整数 $a$、$b$。

## 输出格式

一行两个整数，表示交换后的 $b$ 和 $a$。

## 说明

请体会：函数里的形参是实参的副本；想改到调用者的变量，必须传地址并在函数里解引用。
""",
    "solution": r"""
#include <stdio.h>

void swap(int *a, int *b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

int main(void) {
    int a, b;
    if (scanf("%d %d", &a, &b) != 2) return 0;
    swap(&a, &b);
    printf("%d %d\n", a, b);
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(201)
    cases = []
    cases.append(("样例", "3 5\n"))
    cases.append(("相等", "7 7\n"))
    cases.append(("一正一负", "-12 34\n"))
    for _ in range(5):
        cases.append(("随机整数", "%d %d\n" % (rng.randint(-1000, 1000), rng.randint(-1000, 1000))))
    cases.append(("正边界", "1000000000 -1000000000\n"))
    cases.append(("零", "0 0\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    a, b = text.split()
    return "%s %s\n" % (b, a)
""",
}

P02 = {
    "chapter": "pointer",
    "slug": "p02-sort-three",
    "order": 2,
    "title": "三个数的排序（指针版）",
    "difficulty": 1,
    "tags": ["指针", "函数参数", "比较"],
    "summary": "用三个指针参数把三个数排成升序，练习指针之间的比较与交换。",
    "time_limit_ms": 1000,
    "constraints": [
        "`-10^9 <= a, b, c <= 10^9`",
        "三个整数在同一行输入",
    ],
    "out_of_scope": [
        "不需要处理相等以外的特殊情况",
        "整数比较不会溢出",
    ],
    "hints": [
        "写 `void sort3(int *a, int *b, int *c)`，内部调用已经写好的 `swap`",
        "先用两两比较把最小值换到 `*a`，再处理 `*b` 和 `*c`",
        "注意所有比较都用解引用后的值",
    ],
    "scales": ["样例（3 1 2）", "三个数相同与已经有序", "含负数的小数据", "随机整数",
               "±10^9 的极端值"],
    "samples": [{"input": "3 1 2\n", "output": "1 2 3\n"}],
    "statement": r"""
## 题目描述

读入三个整数，用带指针参数的函数把它们按从小到大排序后输出。

## 输入格式

一行三个整数 $a$、$b$、$c$。

## 输出格式

一行三个整数，按升序排列。

## 说明

请自己写 `swap(int *, int *)` 和 `sort3(int *, int *, int *)`，不要直接写三个 `if` 输出。
""",
    "solution": r"""
#include <stdio.h>

void swap(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

void sort3(int *a, int *b, int *c) {
    if (*a > *b) swap(a, b);
    if (*a > *c) swap(a, c);
    if (*b > *c) swap(b, c);
}

int main(void) {
    int a, b, c;
    if (scanf("%d %d %d", &a, &b, &c) != 3) return 0;
    sort3(&a, &b, &c);
    printf("%d %d %d\n", a, b, c);
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(202)
    cases = []
    cases.append(("样例", "3 1 2\n"))
    cases.append(("三数相同", "4 4 4\n"))
    cases.append(("已经有序", "-5 0 9\n"))
    for _ in range(4):
        cases.append(("随机整数", "%d %d %d\n" % (rng.randint(-100, 100), rng.randint(-100, 100),
                                                rng.randint(-100, 100))))
    cases.append(("全负数", "-9 -2 -100\n"))
    cases.append(("边界值", "-1000000000 1000000000 0\n"))
    cases.append(("降序", "9 5 1\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    nums = sorted(int(x) for x in text.split())
    return " ".join(map(str, nums)) + "\n"
""",
}

P03 = {
    "chapter": "pointer",
    "slug": "p03-array-stats",
    "order": 3,
    "title": "用指针遍历数组",
    "difficulty": 1,
    "tags": ["指针", "指针算术", "数组"],
    "summary": "只用一个指针从头走到尾，求数组的和、最大值和最小值。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 1000`",
        "`-10^6 <= a[i] <= 10^6`",
        "和可能超过 int 范围，请用 long long",
    ],
    "out_of_scope": [
        "n 不会为 0",
        "数组元素可以是负数",
        "不需要输出具体下标",
    ],
    "hints": [
        "`for (const int *p = a; p < a + n; p++)` 就是最典型的指针遍历",
        "最大值和最小值可以初始化为 `*a`",
        "和用 `long long` 累加，避免 n × 10^6 接近 int 上限",
    ],
    "scales": ["样例（n = 5）", "n = 1 与全负数", "n ≤ 20 的随机数据", "n ≤ 500 的随机数据",
               "n = 1000 且元素接近 ±10^6"],
    "samples": [{"input": "5\n1 2 3 4 5\n", "output": "15 5 1\n"}],
    "statement": r"""
## 题目描述

读入一个长度为 $n$ 的整数数组，用指针遍历一遍，输出所有元素的和、最大值和最小值。

## 输入格式

第一行一个整数 $n$。

第二行 $n$ 个整数。

## 输出格式

一行三个数：和、最大值、最小值，用空格分隔。

## 说明

请通过 `p++` 这样的指针移动访问元素，而不是 `a[i]`。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static int a[1005];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    long long sum = 0;
    int max_v = *a, min_v = *a;
    for (const int *p = a; p < a + n; p++) {
        sum += *p;
        if (*p > max_v) max_v = *p;
        if (*p < min_v) min_v = *p;
    }
    printf("%lld %d %d\n", sum, max_v, min_v);
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(203)

    def block(n, lo, hi):
        vals = [rng.randint(lo, hi) for _ in range(n)]
        return "%d\n%s\n" % (n, " ".join(map(str, vals)))

    cases = []
    cases.append(("样例", "5\n1 2 3 4 5\n"))
    cases.append(("n=1", "1\n-7\n"))
    cases.append(("全负数", "5\n-1 -2 -3 -4 -5\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng.randint(2, 20), -1000, 1000)))
    for _ in range(2):
        cases.append(("中等规模随机", block(500, -1000000, 1000000)))
    cases.append(("n=1000 极值", block(1000, -1000000, 1000000)))
    cases.append(("n=1000 全正", block(1000, 0, 1000000)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = list(map(int, lines[1].split()))[:n]
    return "%d %d %d\n" % (sum(vals), max(vals), min(vals))
""",
}

P04 = {
    "chapter": "pointer",
    "slug": "p04-reverse-inplace",
    "order": 4,
    "title": "原地逆置数组",
    "difficulty": 2,
    "tags": ["指针", "双指针", "原地操作"],
    "summary": "用首尾两个指针向中间靠拢，原地反转数组。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 20000`",
        "`-10^9 <= a[i] <= 10^9`",
        "要求原地逆置，不能额外开一个长度为 n 的数组",
    ],
    "out_of_scope": [
        "n 不会为 0",
        "输出只需要一行，元素之间用单个空格分隔",
        "末尾是否有多余空格不影响判题",
    ],
    "hints": [
        "`int *left = a, *right = a + n - 1;`",
        "`while (left < right) { swap(left, right); left++; right--; }`",
        "奇数个元素时中间那个不用动",
    ],
    "scales": ["样例（n = 5）", "n = 1 与 n = 2", "n ≤ 20 的随机数据",
               "n = 10000 的随机数据", "n = 20000 的随机数据"],
    "samples": [{"input": "5\n1 2 3 4 5\n", "output": "5 4 3 2 1\n"}],
    "statement": r"""
## 题目描述

读入一个长度为 $n$ 的数组，把它原地逆置（即反转元素顺序），然后输出。

## 输入格式

第一行一个整数 $n$。

第二行 $n$ 个整数。

## 输出格式

一行 $n$ 个整数，表示逆置后的数组。

## 说明

请用两个指针从两端向中间移动，直接交换元素，不要新建数组。
""",
    "solution": r"""
#include <stdio.h>

void swap(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static int a[20005];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    int *left = a;
    int *right = a + n - 1;
    while (left < right) {
        swap(left, right);
        left++;
        right--;
    }
    for (int i = 0; i < n; i++) {
        printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
    }
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(204)

    def block(n):
        vals = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
        return "%d\n%s\n" % (n, " ".join(map(str, vals)))

    cases = []
    cases.append(("样例", "5\n1 2 3 4 5\n"))
    cases.append(("n=1", "1\n42\n"))
    cases.append(("n=2", "2\n-1 1\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng.randint(3, 20))))
    for _ in range(2):
        cases.append(("中等规模随机", block(10000)))
    cases.append(("n=20000", block(20000)))
    cases.append(("n=19999（奇数）", block(19999)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = list(map(int, lines[1].split()))[:n]
    return " ".join(map(str, reversed(vals))) + "\n"
""",
}

P05 = {
    "chapter": "pointer",
    "slug": "p05-strlen",
    "order": 5,
    "title": "指针版 strlen",
    "difficulty": 2,
    "tags": ["指针", "字符串", "const"],
    "summary": "只用一个指针数到 '\\0'，自己实现字符串长度函数。",
    "time_limit_ms": 1000,
    "constraints": [
        "一行字符串，长度在 `1` 到 `5000` 之间",
        "字符串可能包含空格、数字和标点，但不会包含换行符",
        "行末的换行符不计入长度，行内空格计入长度",
    ],
    "out_of_scope": [
        "不涉及中文等多字节字符，按字节计数即可",
        "不需要处理空行",
        "不需要处理超过 5000 字符的输入",
    ],
    "hints": [
        "`const char *p = s; while (*p != '\\0') p++; return p - s;`（这里写的是 C 的转义字符）",
        "用 `fgets` 读整行，读完后把末尾的 `'\\n'` 去掉再计数",
        "注意 `fgets` 会把换行符也读进来，别把它算进长度",
    ],
    "scales": ["样例（含空格）", "单个字符与全部空格", "含标点的随机字符串",
               "长度 1000 的随机字符串", "长度 5000 的随机字符串"],
    "samples": [{"input": "hello world\n", "output": "11\n"}],
    "statement": r"""
## 题目描述

实现一个只接受 `const char *` 参数的字符串长度函数，读入一行字符串后输出它的长度。

## 输入格式

一行字符串（可能包含空格）。

## 输出格式

一行一个整数，表示字符个数。

## 说明

- 不要调用 `strlen`，请自己用指针数到字符串结束符 `'\0'`。
- 行末的换行符是输入格式的一部分，不计入长度；行内空格要计入。
""",
    "solution": r"""
#include <stdio.h>

size_t my_strlen(const char *s) {
    const char *p = s;
    while (*p != '\0') p++;
    return (size_t)(p - s);
}

int main(void) {
    char buf[5005];
    if (fgets(buf, sizeof buf, stdin) == NULL) return 0;
    size_t len = my_strlen(buf);
    if (len > 0 && buf[len - 1] == '\n') len--;
    printf("%zu\n", len);
    return 0;
}
""",
    "gen": r"""
import random
import string


def generate():
    rng = random.Random(205)
    alphabet = string.ascii_letters + string.digits + " .,!?-"

    def line_of(n):
        return "".join(rng.choice(alphabet) for _ in range(n)) + "\n"

    cases = []
    cases.append(("样例", "hello world\n"))
    cases.append(("单个字符", "x\n"))
    cases.append(("全是空格", "     \n"))
    cases.append(("含标点", "C is fun! really?\n"))
    for _ in range(3):
        cases.append(("小随机", line_of(rng.randint(5, 30))))
    cases.append(("长度 1000", line_of(1000)))
    cases.append(("长度 5000", line_of(5000)))
    cases.append(("以空格结尾", line_of(100) + "   \n"))
    return cases
""",
    "brute": r"""
def solve(text):
    # 输入文件里最后一行可能没有换行符；去掉行末换行后计字节数
    line = text.split("\n")[0] if "\n" in text else text
    return "%d\n" % len(line)
""",
}

PROBLEMS = [P01, P02, P03, P04, P05]

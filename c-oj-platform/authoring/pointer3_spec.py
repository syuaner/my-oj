"""指针章节（11-15）：动态内存、二维指针、函数指针。"""

P11 = {
    "chapter": "pointer",
    "slug": "p11-malloc-sort",
    "order": 11,
    "title": "动态数组与排序",
    "difficulty": 3,
    "tags": ["指针", "malloc", "qsort", "动态内存"],
    "summary": "用 malloc 按需申请数组，排序后释放，养成动态内存的好习惯。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 20000`",
        "`-10^9 <= a[i] <= 10^9`",
        "输出为一行，元素之间用空格分隔",
    ],
    "out_of_scope": [
        "内存分配不会失败，但仍建议检查返回值",
        "不需要处理重复元素，正常排序即可",
        "不需要输出原始顺序",
    ],
    "hints": [
        "`int *a = malloc(sizeof(int) * n);` 申请，用完 `free(a);`",
        "`qsort(a, n, sizeof(int), cmp)` 的第一个参数是数组首地址",
        "比较函数用 `(*(const int *)a > *(const int *)b) - (*(const int *)a < *(const int *)b)` 避免减法溢出",
    ],
    "scales": ["样例（n = 5）", "n = 1 与全部相同", "n ≤ 20 的随机数据", "n = 10000 的随机数据",
               "n = 20000，含大量重复值"],
    "samples": [{"input": "5\n5 1 4 2 3\n", "output": "1 2 3 4 5\n"}],
    "statement": r"""
## 题目描述

读入 $n$ 个整数，用 `malloc` 申请一块大小为 $n$ 的动态数组存放它们，排序后输出，最后释放内存。

## 输入格式

第一行一个整数 $n$。

第二行 $n$ 个整数。

## 输出格式

一行 $n$ 个整数，按从小到大排列。

## 说明

请用 `malloc` 而不是固定大小的数组，并在程序结束前 `free`。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

int cmp(const void *pa, const void *pb) {
    int a = *(const int *)pa;
    int b = *(const int *)pb;
    return (a > b) - (a < b);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    int *a = malloc(sizeof(int) * (size_t)n);
    if (a == NULL) return 0;
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    qsort(a, (size_t)n, sizeof(int), cmp);
    for (int i = 0; i < n; i++) {
        printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
    }
    free(a);
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(211)

    def block(n, lo=-10 ** 9, hi=10 ** 9):
        vals = [rng.randint(lo, hi) for _ in range(n)]
        return "%d\n%s\n" % (n, " ".join(map(str, vals)))

    cases = []
    cases.append(("样例", "5\n5 1 4 2 3\n"))
    cases.append(("n=1", "1\n0\n"))
    cases.append(("全部相同", "6\n7 7 7 7 7 7\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng.randint(2, 20))))
    cases.append(("n=10000", block(10000)))
    cases.append(("n=20000", block(20000)))
    vals = [str(rng.randint(0, 5)) for _ in range(20000)]
    cases.append(("大量重复值", "20000\n" + " ".join(vals) + "\n"))
    cases.append(("已排序逆序输入", "1000\n" + " ".join(str(i) for i in range(1000, 0, -1)) + "\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = sorted(map(int, lines[1].split()))[:n]
    return " ".join(map(str, vals)) + "\n"
""",
}

P12 = {
    "chapter": "pointer",
    "slug": "p12-matrix-transpose",
    "order": 12,
    "title": "矩阵转置（行指针）",
    "difficulty": 3,
    "tags": ["指针", "二维数组", "行指针"],
    "summary": "用指向一维数组的指针访问二维数组，实现矩阵转置。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n, m <= 200`",
        "`-1000 <= a[i][j] <= 1000`",
        "输出 $m$ 行，每行 $n$ 个整数",
    ],
    "out_of_scope": [
        "矩阵不会为空",
        "不需要处理小数",
        "转置后直接输出，不需要保存到新矩阵",
    ],
    "hints": [
        "`int (*p)[205] = a;` 表示 p 指向「含 205 个 int 的一维数组」",
        "`p[i][j]` 与 `*(*(p + i) + j)` 等价，先用熟悉的写法也可以",
        "转置输出时外层循环列、内层循环行",
    ],
    "scales": ["样例（2×3）", "1×1、1×m、n×1", "随机 20×30", "随机 150×150",
               "200×200 最大规模"],
    "samples": [
        {"input": "2 3\n1 2 3\n4 5 6\n", "output": "1 4\n2 5\n3 6\n"},
    ],
    "statement": r"""
## 题目描述

读入一个 $n$ 行 $m$ 列的整数矩阵，输出它的转置（$m$ 行 $n$ 列）。

要求使用「指向一维数组的指针」来访问二维数组。

## 输入格式

第一行两个整数 $n$、$m$。

接下来 $n$ 行，每行 $m$ 个整数。

## 输出格式

共 $m$ 行，每行 $n$ 个整数。

## 说明

常见的声明是 `int a[205][205];` 和 `int (*p)[205] = a;`，然后通过 `p[i][j]` 访问。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    static int a[205][205];
    int (*p)[205] = a;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            scanf("%d", &p[i][j]);
        }
    }
    for (int j = 0; j < m; j++) {
        for (int i = 0; i < n; i++) {
            printf("%d%c", p[i][j], i + 1 == n ? '\n' : ' ');
        }
    }
    return 0;
}
""",
    "gen": r"""
import random


def build(n, m):
    lines = ["%d %d" % (n, m)]
    for _ in range(n):
        lines.append(" ".join(str(rng.randint(-1000, 1000)) for _ in range(m)))
    return "\n".join(lines) + "\n"


rng = random.Random(212)


def generate():
    cases = []
    cases.append(("样例", "2 3\n1 2 3\n4 5 6\n"))
    cases.append(("1x1", build(1, 1)))
    cases.append(("1x5", build(1, 5)))
    cases.append(("5x1", build(5, 1)))
    for _ in range(3):
        cases.append(("随机 20x30", build(20, 30)))
    cases.append(("随机 120x80", build(120, 80)))
    cases.append(("随机 150x150", build(150, 150)))
    cases.append(("200x200", build(200, 200)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n, m = map(int, lines[0].split())
    mat = [list(map(int, lines[i + 1].split())) for i in range(n)]
    out = []
    for j in range(m):
        out.append(" ".join(str(mat[i][j]) for i in range(n)))
    return "\n".join(out) + "\n"
""",
}

P13 = {
    "chapter": "pointer",
    "slug": "p13-int-double-pointer",
    "order": 13,
    "title": "二级指针动态二维数组",
    "difficulty": 4,
    "tags": ["指针", "二级指针", "malloc"],
    "summary": "用 int** 逐行申请二维数组，求每行与每列的和。",
    "time_limit_ms": 2000,
    "constraints": [
        "`1 <= n, m <= 200`",
        "`-1000 <= a[i][j] <= 1000`",
        "行和与列和都在 int 范围内",
    ],
    "out_of_scope": [
        "矩阵不会为空",
        "不需要处理分配失败（但建议仍然检查）",
        "输出两行，第一行 n 个数，第二行 m 个数",
    ],
    "hints": [
        "`int **mat = malloc(n * sizeof(int *));` 然后 `mat[i] = malloc(m * sizeof(int));`",
        "释放时先逐行 `free(mat[i])`，再 `free(mat)`",
        "行和用 `mat[i][j]`，列和用同一个循环顺手累加 `col[j] += mat[i][j]`",
    ],
    "scales": ["样例（2×3）", "1×1 与单行单列", "随机 20×20", "随机 150×150",
               "200×200 最大规模"],
    "samples": [
        {"input": "2 3\n1 2 3\n4 5 6\n", "output": "6 15\n5 7 9\n"},
    ],
    "statement": r"""
## 题目描述

读入一个 $n$ 行 $m$ 列的矩阵，输出每一行的和与每一列的和。

要求用 `int **` 逐行申请二维数组（每个 `mat[i]` 单独 `malloc`）。

## 输入格式

第一行两个整数 $n$、$m$。

接下来 $n$ 行，每行 $m$ 个整数。

## 输出格式

第一行 $n$ 个整数，表示各行的和。

第二行 $m$ 个整数，表示各列的和。

## 说明

请在程序结束前把申请的内存全部释放，避免内存泄漏。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;

    int **mat = malloc(sizeof(int *) * (size_t)n);
    if (mat == NULL) return 0;
    for (int i = 0; i < n; i++) {
        mat[i] = malloc(sizeof(int) * (size_t)m);
        if (mat[i] == NULL) return 0;
        for (int j = 0; j < m; j++) {
            scanf("%d", &mat[i][j]);
        }
    }

    int *row = calloc((size_t)n, sizeof(int));
    int *col = calloc((size_t)m, sizeof(int));
    if (row == NULL || col == NULL) return 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            row[i] += mat[i][j];
            col[j] += mat[i][j];
        }
    }
    for (int i = 0; i < n; i++) {
        printf("%d%c", row[i], i + 1 == n ? '\n' : ' ');
    }
    for (int j = 0; j < m; j++) {
        printf("%d%c", col[j], j + 1 == m ? '\n' : ' ');
    }

    for (int i = 0; i < n; i++) free(mat[i]);
    free(mat);
    free(row);
    free(col);
    return 0;
}
""",
    "gen": r"""
import random

rng = random.Random(213)


def build(n, m):
    lines = ["%d %d" % (n, m)]
    for _ in range(n):
        lines.append(" ".join(str(rng.randint(-1000, 1000)) for _ in range(m)))
    return "\n".join(lines) + "\n"


def generate():
    cases = []
    cases.append(("样例", "2 3\n1 2 3\n4 5 6\n"))
    cases.append(("1x1", build(1, 1)))
    cases.append(("单行多列", build(1, 50)))
    cases.append(("单列多行", build(50, 1)))
    for _ in range(3):
        cases.append(("随机 20x20", build(20, 20)))
    cases.append(("随机 120x80", build(120, 80)))
    cases.append(("随机 150x150", build(150, 150)))
    cases.append(("200x200", build(200, 200)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n, m = map(int, lines[0].split())
    mat = [list(map(int, lines[i + 1].split())) for i in range(n)]
    row = [sum(r) for r in mat]
    col = [sum(mat[i][j] for i in range(n)) for j in range(m)]
    return " ".join(map(str, row)) + "\n" + " ".join(map(str, col)) + "\n"
""",
}

P14 = {
    "chapter": "pointer",
    "slug": "p14-function-pointer-calc",
    "order": 14,
    "title": "函数指针计算器",
    "difficulty": 3,
    "tags": ["指针", "函数指针", "运算符"],
    "summary": "用函数指针表把运算符映射到函数，实现一个简单的计算器。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 1000`",
        "`-10^9 <= a, b <= 10^9`",
        "`op` 只会是 `+`、`-`、`*`、`/`、`%`",
        "`/` 和 `%` 保证 `b != 0`",
        "所有结果都在 long long 范围内",
    ],
    "out_of_scope": [
        "不需要处理除零",
        "除法向零取整，取模结果的符号与被除数相同（与 C 语言一致）",
        "表达式没有括号，每行只有一个运算",
    ],
    "hints": [
        "`typedef long long (*BinOp)(long long, long long);`",
        "把 `{'+', add}` 这样的结构体放进数组，遍历查找运算符",
        "找到后调用 `entry.fn(a, b)`，和普通函数调用写法一致",
    ],
    "scales": ["样例（四则运算）", "零与单位值", "负数除法与取模", "随机 200 条表达式",
               "n = 1000 且包含边界值"],
    "samples": [
        {"input": "2\n7 + 5\n-7 / 2\n", "output": "12\n-3\n"},
    ],
    "statement": r"""
## 题目描述

实现一个支持 `+`、`-`、`*`、`/`、`%` 的计算器，每行一个表达式 `a op b`。

要求把五个运算分别写成函数，并用函数指针数组按运算符查表调用。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行形如 `a op b`，其中 `a`、`b` 是整数，`op` 是运算符。

## 输出格式

共 $n$ 行，每行一个整数，表示对应表达式的结果。

## 说明

- 除法向零取整，例如 `-7 / 2` 的结果是 `-3`。
- 取模结果的符号与被除数相同，例如 `-7 % 2` 的结果是 `-1`。
- 请使用函数指针表，不要用一长串 `if/else`。
""",
    "solution": r"""
#include <stdio.h>

typedef long long (*BinOp)(long long, long long);

static long long op_add(long long a, long long b) { return a + b; }
static long long op_sub(long long a, long long b) { return a - b; }
static long long op_mul(long long a, long long b) { return a * b; }
static long long op_div(long long a, long long b) { return a / b; }
static long long op_mod(long long a, long long b) { return a % b; }

typedef struct {
    char symbol;
    BinOp fn;
} Entry;

static const Entry table[] = {
    {'+', op_add},
    {'-', op_sub},
    {'*', op_mul},
    {'/', op_div},
    {'%', op_mod},
};

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    for (int i = 0; i < n; i++) {
        long long a, b;
        char op;
        if (scanf("%lld %c %lld", &a, &op, &b) != 3) return 0;
        long long result = 0;
        int found = 0;
        for (size_t k = 0; k < sizeof(table) / sizeof(table[0]); k++) {
            if (table[k].symbol == op) {
                result = table[k].fn(a, b);
                found = 1;
                break;
            }
        }
        if (found) printf("%lld\n", result);
    }
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(214)
    cases = []

    def expr(a, op, b):
        return "%d %s %d" % (a, op, b)

    def block(lines):
        return "%d\n%s\n" % (len(lines), "\n".join(lines))

    cases.append(("样例", "2\n7 + 5\n-7 / 2\n"))
    cases.append(("零与单位", "4\n0 + 0\n5 * 1\n0 - 9\n8 / 1\n"))
    cases.append(("负数除法与取模", "6\n-7 / 2\n7 / -2\n-7 % 2\n7 % -2\n-7 % -2\n-9 / 4\n"))
    small = [expr(rng.randint(-100, 100), rng.choice("+-*"), rng.randint(-100, 100)) for _ in range(20)]
    cases.append(("小随机加减乘", block(small)))
    divs = [expr(rng.randint(-1000, 1000), rng.choice("/%"), rng.choice([-7, -3, -1, 1, 2, 5, 9, 13]))
            for _ in range(20)]
    cases.append(("除法与取模", block(divs)))
    for _ in range(3):
        lines = []
        for _ in range(200):
            op = rng.choice("+-*/%")
            a = rng.randint(-10 ** 9, 10 ** 9)
            b = rng.randint(-10 ** 9, 10 ** 9)
            if op in "/%" and b == 0:
                b = 1
            lines.append(expr(a, op, b))
        cases.append(("随机 200 条", block(lines)))
    cases.append(("含边界值", block([
        expr(10 ** 9, "*", 10 ** 9), expr(-10 ** 9, "*", 10 ** 9),
        expr(10 ** 9, "-", -10 ** 9), expr(10 ** 9, "%", 7),
    ])))
    lines = []
    for _ in range(1000):
        op = rng.choice("+-*/%")
        a = rng.randint(-10 ** 9, 10 ** 9)
        b = rng.randint(1, 1000) if op in "/%" else rng.randint(-10 ** 9, 10 ** 9)
        lines.append(expr(a, op, b))
    cases.append(("n=1000", block(lines)))
    return cases
""",
    "brute": r"""
def cdiv(a, b):
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def cmod(a, b):
    return a - cdiv(a, b) * b


def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    out = []
    for i in range(1, n + 1):
        a, op, b = lines[i].split()
        a, b = int(a), int(b)
        if op == "+":
            v = a + b
        elif op == "-":
            v = a - b
        elif op == "*":
            v = a * b
        elif op == "/":
            v = cdiv(a, b)
        else:
            v = cmod(a, b)
        out.append(str(v))
    return "\n".join(out) + "\n"
""",
}

P15 = {
    "chapter": "pointer",
    "slug": "p15-comparator-select",
    "order": 15,
    "title": "按关键字选择比较器",
    "difficulty": 4,
    "tags": ["指针", "函数指针", "qsort", "排序"],
    "summary": "准备三个比较函数，根据用户选择的 key 用函数指针挑一个交给 qsort。",
    "time_limit_ms": 1500,
    "constraints": [
        "`1 <= n <= 20000`",
        "姓名只含小写字母，长度不超过 10，且互不相同",
        "`0 <= score <= 750`",
        "`1 <= age <= 100`",
        "`key` 只会是 `1`、`2`、`3`",
    ],
    "out_of_scope": [
        "姓名互不相同，因此三种排序结果都唯一",
        "不需要处理多个关键字相同的情况（姓名已保证不同）",
        "key = 3 时只按姓名升序",
    ],
    "hints": [
        "三个比较函数签名完全相同：`int cmp_x(const void *, const void *)`",
        "`int (*cmp)(const void *, const void *) = key == 1 ? cmp_score : ...;`",
        "key = 1：分数降序；key = 2：年龄升序；key = 3：姓名升序；后两个都比较姓名收尾",
    ],
    "scales": ["样例（key = 1）", "n = 1 与三种 key 的小数据", "n ≤ 50 的随机数据",
               "n = 10000 的随机数据", "n = 20000 的随机数据"],
    "samples": [
        {"input": "3\namy 600 20\nbob 700 19\ncid 600 18\n1\n",
         "output": "bob 700 19\namy 600 20\ncid 600 18\n"},
    ],
    "statement": r"""
## 题目描述

给出 $n$ 名学生的姓名、分数和年龄，再给出排序关键字 `key`：

- `key = 1`：按分数从高到低；分数相同按姓名升序；
- `key = 2`：按年龄从小到大；年龄相同按姓名升序；
- `key = 3`：按姓名升序。

请输出排序后的名单。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行一个姓名、分数和年龄。

最后一行一个整数 `key`。

## 输出格式

共 $n$ 行，每行依次输出姓名、分数、年龄。

## 说明

要求写三个比较函数，再用一个函数指针变量根据 `key` 选择其中一个传给 `qsort`。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[12];
    int score;
    int age;
} Student;

int cmp_score(const void *pa, const void *pb) {
    const Student *a = (const Student *)pa;
    const Student *b = (const Student *)pb;
    if (a->score != b->score) return b->score - a->score;
    return strcmp(a->name, b->name);
}

int cmp_age(const void *pa, const void *pb) {
    const Student *a = (const Student *)pa;
    const Student *b = (const Student *)pb;
    if (a->age != b->age) return a->age - b->age;
    return strcmp(a->name, b->name);
}

int cmp_name(const void *pa, const void *pb) {
    const Student *a = (const Student *)pa;
    const Student *b = (const Student *)pb;
    return strcmp(a->name, b->name);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Student *arr = malloc(sizeof(Student) * (size_t)n);
    if (arr == NULL) return 0;
    for (int i = 0; i < n; i++) {
        if (scanf("%11s %d %d", arr[i].name, &arr[i].score, &arr[i].age) != 3) return 0;
    }
    int key;
    if (scanf("%d", &key) != 1) return 0;

    int (*cmp)(const void *, const void *) = cmp_score;
    if (key == 2) cmp = cmp_age;
    else if (key == 3) cmp = cmp_name;

    qsort(arr, (size_t)n, sizeof(Student), cmp);
    for (int i = 0; i < n; i++) {
        printf("%s %d %d\n", arr[i].name, arr[i].score, arr[i].age);
    }
    free(arr);
    return 0;
}
""",
    "gen": r"""
import random
import string


def rand_name(rng, used):
    while True:
        name = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(3, 8)))
        if name not in used:
            used.add(name)
            return name


def block(rng, n):
    used = set()
    lines = [str(n)]
    for _ in range(n):
        lines.append("%s %d %d" % (rand_name(rng, used), rng.randint(0, 750),
                                   rng.randint(1, 100)))
    lines.append(str(rng.randint(1, 3)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(215)
    cases = []
    cases.append(("样例（key=1）", "3\namy 600 20\nbob 700 19\ncid 600 18\n1\n"))
    cases.append(("n=1", "1\nsolo 0 1\n3\n"))
    cases.append(("key=2 小数据", "4\nzzz 100 30\naaa 200 30\nmmm 150 20\nbbb 300 10\n2\n"))
    cases.append(("key=3 小数据", "4\nzzz 100 30\naaa 200 30\nmmm 150 20\nbbb 300 10\n3\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng, rng.randint(5, 50))))
    cases.append(("n=10000 key=1", block(rng, 10000)))
    cases.append(("n=20000 key=2", block(rng, 20000)))
    cases.append(("n=20000 key=3", block(rng, 20000)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    rows = []
    for i in range(1, n + 1):
        name, score, age = lines[i].split()
        rows.append((name, int(score), int(age)))
    key = int(lines[n + 1])
    if key == 1:
        rows.sort(key=lambda r: (-r[1], r[0]))
    elif key == 2:
        rows.sort(key=lambda r: (r[2], r[0]))
    else:
        rows.sort(key=lambda r: r[0])
    return "".join("%s %d %d\n" % r for r in rows)
""",
}

PROBLEMS = [P11, P12, P13, P14, P15]

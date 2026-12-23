"""结构体章节（1-5）。"""

# ---------------------------------------------------------------- S01
S01 = {
    "chapter": "struct",
    "slug": "s01-best-student",
    "order": 1,
    "title": "谁的总分最高",
    "difficulty": 1,
    "tags": ["结构体", "读入", "最值"],
    "summary": "把姓名和三科成绩打包成结构体，找出总分最高的人。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 100`",
        "姓名只含大小写英文字母，长度不超过 19，不含空格",
        "每科成绩都是 `0` 到 `100` 之间的整数",
        "总分相同时，输出最先输入的那位学生",
    ],
    "out_of_scope": [
        "姓名不会出现空格或中文，不需要处理带空格的姓名",
        "输入保证格式正确，不需要检查数据是否合法",
        "不会出现 n = 0 的情况",
    ],
    "hints": [
        "先定义 `typedef struct { char name[20]; int total; } Student;`",
        "用 `Student best` 保存当前最优，读入一个就与它比较，结构体可以直接整体赋值",
        "总分最大用 `>` 而不是 `>=`，这样并列时自然保留先出现的人",
    ],
    "scales": ["样例（n = 3）", "n = 1 与并列最高分", "n ≤ 10 的随机数据",
               "n 接近 100 的随机数据", "n = 100 且所有人总分相同"],
    "samples": [
        {"input": "3\nAlice 90 80 70\nBob 85 90 75\nCarol 80 80 80\n",
         "output": "Bob 250\n"},
    ],
    "statement": r"""
## 题目描述

期末考试结束了，老师想知道三科总分最高的学生是谁。

给出 $n$ 名学生的姓名和三科成绩，请找出总分最高的学生，输出他的姓名和总分。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行一个姓名和三个整数，依次表示三科成绩，姓名与数字之间用一个空格分隔。

## 输出格式

一行，输出总分最高学生的姓名和总分，中间用一个空格分隔。

## 说明

- 总分按三科相加计算。
- 如果有多名学生总分相同，输出**最先输入**的那一位。
""",
    "solution": r"""
#include <stdio.h>

typedef struct {
    char name[20];
    int total;
} Student;

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;

    Student best;
    best.name[0] = '\0';
    best.total = -1;

    for (int i = 0; i < n; i++) {
        char name[20];
        int a, b, c;
        if (scanf("%19s %d %d %d", name, &a, &b, &c) != 4) return 0;
        Student cur;
        int j = 0;
        while (name[j] != '\0' && j < 19) {
            cur.name[j] = name[j];
            j++;
        }
        cur.name[j] = '\0';
        cur.total = a + b + c;
        if (cur.total > best.total) {
            best = cur;
        }
    }

    printf("%s %d\n", best.name, best.total);
    return 0;
}
""",
    "gen": r"""
import random


def rand_name(rng, length=5):
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return "".join(rng.choice(letters) for _ in range(length))


def block(rng, n, hi=100):
    lines = [str(n)]
    for _ in range(n):
        lines.append("%s %d %d %d" % (rand_name(rng), rng.randint(0, hi),
                                      rng.randint(0, hi), rng.randint(0, hi)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(101)
    cases = []
    cases.append(("样例", "3\nAlice 90 80 70\nBob 85 90 75\nCarol 80 80 80\n"))
    cases.append(("n=1", "1\nZoe 100 99 98\n"))
    cases.append(("并列最高分", "3\nAnn 100 0 0\nBen 50 50 0\nCid 0 0 100\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng, rng.randint(2, 10))))
    for _ in range(3):
        cases.append(("中等规模随机", block(rng, rng.randint(50, 100))))
    lines = ["100"]
    for _ in range(100):
        lines.append("%s 100 100 100" % rand_name(rng))
    cases.append(("最大规模 / 全部并列", "\n".join(lines) + "\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    best_name, best_total = None, -1
    for i in range(1, n + 1):
        name, a, b, c = lines[i].split()
        total = int(a) + int(b) + int(c)
        if total > best_total:
            best_name, best_total = name, total
    return "%s %d\n" % (best_name, best_total)
""",
}

# ---------------------------------------------------------------- S02
S02 = {
    "chapter": "struct",
    "slug": "s02-score-rank",
    "order": 2,
    "title": "成绩排名",
    "difficulty": 2,
    "tags": ["结构体", "排序", "比较规则"],
    "summary": "按总分从高到低排名，同分按姓名字典序，练习结构体排序。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 2000`",
        "姓名只含小写英文字母，长度不超过 15，且互不相同",
        "总分是 `0` 到 `750` 之间的整数",
    ],
    "out_of_scope": [
        "总分相同且姓名也相同的情况不会出现",
        "不需要处理名次并列的显示方式，逐行输出排序结果即可",
        "输入保证格式正确",
    ],
    "hints": [
        "`qsort` 的比较函数签名是 `int cmp(const void *a, const void *b)`，记得把 `void *` 转回结构体指针",
        "比较函数里先比分数，分数相同再用 `strcmp` 比姓名",
        "分数降序写 `b->score - a->score`，姓名升序写 `strcmp(a->name, b->name)`",
    ],
    "scales": ["样例（n = 4）", "n = 1 与全部分数相同", "n ≤ 10 的随机数据",
               "n ≤ 500 的随机数据", "n = 2000 的随机数据（含大量同分）"],
    "samples": [
        {"input": "4\namy 600\nbob 640\ncarl 600\ndave 590\n",
         "output": "bob 640\namy 600\ncarl 600\ndave 590\n"},
    ],
    "statement": r"""
## 题目描述

给出 $n$ 名学生的姓名和总分，请按总分从高到低输出名单。

总分相同的学生，按姓名的字典序从小到大排列。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行一个姓名和一个整数，表示该学生的总分。

## 输出格式

共 $n$ 行，每行一个姓名和总分，表示排名后的名单。

## 说明

字典序指按英文字母顺序逐个字符比较，例如 `amy` 排在 `bob` 前面。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[16];
    int score;
} Student;

int cmp(const void *pa, const void *pb) {
    const Student *a = (const Student *)pa;
    const Student *b = (const Student *)pb;
    if (a->score != b->score) return b->score - a->score;
    return strcmp(a->name, b->name);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Student *stu = malloc(sizeof(Student) * (size_t)n);
    if (stu == NULL) return 0;
    for (int i = 0; i < n; i++) {
        scanf("%15s %d", stu[i].name, &stu[i].score);
    }
    qsort(stu, (size_t)n, sizeof(Student), cmp);
    for (int i = 0; i < n; i++) {
        printf("%s %d\n", stu[i].name, stu[i].score);
    }
    free(stu);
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


def block(rng, n, low=0, high=750):
    used = set()
    lines = [str(n)]
    for _ in range(n):
        lines.append("%s %d" % (rand_name(rng, used), rng.randint(low, high)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(102)
    cases = []
    cases.append(("样例", "4\namy 600\nbob 640\ncarl 600\ndave 590\n"))
    cases.append(("n=1", "1\nonly 750\n"))
    cases.append(("全部分数相同", "5\nbbb 500\naaa 500\nccc 500\neee 500\nddd 500\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng, rng.randint(5, 12), 600, 750)))
    for _ in range(3):
        cases.append(("中等规模随机", block(rng, rng.randint(100, 500), 300, 700)))
    lines = ["2000"]
    used = set()
    for _ in range(2000):
        lines.append("%s %d" % (rand_name(rng, used), rng.randint(650, 750)))
    cases.append(("最大规模 / 大范围同分", "\n".join(lines) + "\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    rows = []
    for i in range(1, n + 1):
        name, score = lines[i].split()
        rows.append((name, int(score)))
    rows.sort(key=lambda r: (-r[1], r[0]))
    return "".join("%s %d\n" % (name, score) for name, score in rows)
""",
}

# ---------------------------------------------------------------- S03
S03 = {
    "chapter": "struct",
    "slug": "s03-complex",
    "order": 3,
    "title": "复数运算",
    "difficulty": 2,
    "tags": ["结构体", "函数", "返回值"],
    "summary": "用结构体表示复数，实现加、减、乘三个函数并规范输出。",
    "time_limit_ms": 1000,
    "constraints": [
        "`-1000 <= a, b, c, d <= 1000`",
        "运算符只会是 `+`、`-`、`*` 之一",
        "运算结果保证在 int 范围内",
    ],
    "out_of_scope": [
        "不涉及除法，也不需要考虑除以零",
        "不需要处理小数，所有输入和输出都是整数",
        "虚部为 0 时输出一个整数即可，不需要额外的格式判断",
    ],
    "hints": [
        "定义 `typedef struct { int re, im; } Complex;`",
        "乘法公式：`(a+bi)(c+di) = (ac-bd) + (ad+bc)i`",
        "输出时先判断 `im == 0`，再根据正负号决定打印 `+` 还是 `-`，打印负虚部时不要输出两个负号",
    ],
    "scales": ["样例（加法）", "样例（乘法）与零、纯虚数", "结果虚部为 0、减法与随机小整数",
               "随机小整数与 ±1000 边界", "±1000 大乘法（结果可达 2×10^6）"],
    "samples": [
        {"input": "1 2 3 4 +\n", "output": "4+6i\n"},
        {"input": "1 2 3 4 *\n", "output": "-5+10i\n"},
    ],
    "statement": r"""
## 题目描述

复数可以写成 $a + bi$，其中 $a$ 是实部、$b$ 是虚部。

读入两个复数和运算符，输出运算结果。请用结构体表示复数，并把加、减、乘各写成一个函数。

## 输入格式

一行五个部分：$a$、$b$、$c$、$d$、$op$，依次表示第一个复数的实部和虚部、第二个复数的实部和虚部，以及运算符 `op`。

## 输出格式

一行，表示运算结果，格式规定如下：

- 若虚部为 $0$，只输出实部，例如 `5`；
- 否则输出 `a+bi` 或 `a-bi` 的形式，例如 `3+2i`、`-5-2i`；
- 实部为 $0$ 时也要写出来，例如 `0+3i`；
- 虚部的绝对值不需要省略 `1`，例如 `2+1i` 是合法的。

## 说明

`+`、`-`、`*` 分别表示复数加法、减法和乘法。乘法公式为

$$(a+bi)(c+di) = (ac - bd) + (ad + bc)i$$
""",
    "solution": r"""
#include <stdio.h>

typedef struct {
    int re;
    int im;
} Complex;

Complex add(Complex x, Complex y) {
    Complex z = {x.re + y.re, x.im + y.im};
    return z;
}

Complex sub(Complex x, Complex y) {
    Complex z = {x.re - y.re, x.im - y.im};
    return z;
}

Complex mul(Complex x, Complex y) {
    Complex z;
    z.re = x.re * y.re - x.im * y.im;
    z.im = x.re * y.im + x.im * y.re;
    return z;
}

void print_complex(Complex z) {
    if (z.im == 0) {
        printf("%d\n", z.re);
        return;
    }
    int abs_im = z.im > 0 ? z.im : -z.im;
    printf("%d%c%di\n", z.re, z.im > 0 ? '+' : '-', abs_im);
}

int main(void) {
    int a, b, c, d;
    char op;
    if (scanf("%d %d %d %d %c", &a, &b, &c, &d, &op) != 5) return 0;
    Complex x = {a, b}, y = {c, d}, r;
    switch (op) {
        case '+': r = add(x, y); break;
        case '-': r = sub(x, y); break;
        case '*': r = mul(x, y); break;
        default: return 0;
    }
    print_complex(r);
    return 0;
}
""",
    "gen": r"""
import random


def line(a, b, c, d, op):
    return "%d %d %d %d %s\n" % (a, b, c, d, op)


def generate():
    rng = random.Random(103)
    cases = []
    cases.append(("样例 1（加法）", line(1, 2, 3, 4, "+")))
    cases.append(("样例 2（乘法）", line(1, 2, 3, 4, "*")))
    cases.append(("零与纯虚数", line(0, 1, 0, 2, "*")))
    cases.append(("结果虚部为 0", line(3, 2, 3, -2, "*")))
    cases.append(("减法得到负数", line(-5, 2, 3, 7, "-")))
    for _ in range(3):
        cases.append(("随机小整数", line(rng.randint(-10, 10), rng.randint(-10, 10),
                                        rng.randint(-10, 10), rng.randint(-10, 10),
                                        rng.choice("+-*"))))
    cases.append(("边界值", line(-1000, 1000, 1000, -1000, "*")))
    cases.append(("较大随机乘法", line(rng.randint(-1000, 1000), rng.randint(-1000, 1000),
                                      rng.randint(-1000, 1000), rng.randint(-1000, 1000), "*")))
    return cases
""",
    "brute": r"""
def solve(text):
    a, b, c, d, op = text.split()
    a, b, c, d = int(a), int(b), int(c), int(d)
    if op == "+":
        re, im = a + c, b + d
    elif op == "-":
        re, im = a - c, b - d
    else:
        re, im = a * c - b * d, a * d + b * c
    if im == 0:
        return "%d\n" % re
    return "%d%s%di\n" % (re, "+" if im > 0 else "-", abs(im))
""",
}

# ---------------------------------------------------------------- S04
S04 = {
    "chapter": "struct",
    "slug": "s04-date-diff",
    "order": 4,
    "title": "两个日期相差几天",
    "difficulty": 2,
    "tags": ["结构体", "函数", "闰年"],
    "summary": "用日期结构体计算两个日期之间的天数，练习闰年判断与函数拆分。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1900 <= year <= 2100`",
        "输入的日期都是合法日期",
        "两个日期可以相同，也可以前后任意",
    ],
    "out_of_scope": [
        "不会出现 2 月 30 日这类非法日期",
        "不涉及时区和时间，只按日历天计算",
        "答案不会超过 int 范围",
    ],
    "hints": [
        "先写 `int is_leap(int y)`：能被 4 整除且不能被 100 整除，或者能被 400 整除",
        "再写 `int days_in_month(int y, int m)`，二月按闰年返回 28 或 29",
        "把日期换算成「从 1900-01-01 起的天数」，两个天数相减取绝对值即可",
    ],
    "scales": ["样例（跨一年）", "同一天与相邻一天", "闰年 2 月 29 日附近",
               "1900-2100 之间的随机日期", "跨 200 年的大跨度日期"],
    "samples": [
        {"input": "2020 1 1 2020 12 31\n", "output": "365\n"},
        {"input": "2024 2 28 2024 3 1\n", "output": "2\n"},
    ],
    "statement": r"""
## 题目描述

给定两个日期，求它们之间相差多少天（取绝对值）。

请定义日期结构体，并把闰年判断、每月天数、日期换算分别写成函数。

## 输入格式

一行六个整数：$y_1$、$m_1$、$d_1$、$y_2$、$m_2$、$d_2$，依次表示两个日期的年、月、日。

## 输出格式

一行一个整数，表示两个日期相差的天数。

## 说明

闰年的判断规则：能被 4 整除但不能被 100 整除，或者能被 400 整除。

例如 `2024 2 28` 到 `2024 3 1`：2024 年是闰年，2 月有 29 天，所以相差 2 天。
""",
    "solution": r"""
#include <stdio.h>

typedef struct {
    int year;
    int month;
    int day;
} Date;

int is_leap(int y) {
    return (y % 4 == 0 && y % 100 != 0) || (y % 400 == 0);
}

int days_in_month(int y, int m) {
    static const int table[13] = {0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    if (m == 2 && is_leap(y)) return 29;
    return table[m];
}

int to_days(Date dt) {
    int total = 0;
    for (int y = 1900; y < dt.year; y++) {
        total += is_leap(y) ? 366 : 365;
    }
    for (int m = 1; m < dt.month; m++) {
        total += days_in_month(dt.year, m);
    }
    total += dt.day - 1;
    return total;
}

int main(void) {
    Date a, b;
    if (scanf("%d %d %d %d %d %d", &a.year, &a.month, &a.day,
              &b.year, &b.month, &b.day) != 6) return 0;
    int diff = to_days(a) - to_days(b);
    if (diff < 0) diff = -diff;
    printf("%d\n", diff);
    return 0;
}
""",
    "gen": r"""
import datetime
import random


def fmt(d):
    return "%d %d %d" % (d.year, d.month, d.day)


def line(a, b):
    return fmt(a) + " " + fmt(b) + "\n"


def generate():
    rng = random.Random(104)
    cases = []
    cases.append(("样例 1（跨一年）", "2020 1 1 2020 12 31\n"))
    cases.append(("样例 2（闰年二月）", "2024 2 28 2024 3 1\n"))
    cases.append(("同一天", "2000 6 15 2000 6 15\n"))
    cases.append(("相邻两天", "1999 12 31 2000 1 1\n"))
    cases.append(("跨闰年 2 月 29 日", line(datetime.date(2024, 2, 28), datetime.date(2024, 3, 2))))
    base = datetime.date(1900, 1, 1)
    span = (datetime.date(2100, 12, 31) - base).days
    for _ in range(3):
        a = base + datetime.timedelta(days=rng.randint(0, span))
        b = base + datetime.timedelta(days=rng.randint(0, span))
        cases.append(("随机日期", line(a, b)))
    cases.append(("世纪边界", "1900 1 1 2000 2 29\n"))
    cases.append(("最大跨度", "1900 1 1 2100 12 31\n"))
    return cases
""",
    "brute": r"""
import datetime


def solve(text):
    y1, m1, d1, y2, m2, d2 = map(int, text.split())
    a = datetime.date(y1, m1, d1)
    b = datetime.date(y2, m2, d2)
    return "%d\n" % abs((a - b).days)
""",
}

# ---------------------------------------------------------------- S05
S05 = {
    "chapter": "struct",
    "slug": "s05-student-lookup",
    "order": 5,
    "title": "按学号查姓名",
    "difficulty": 2,
    "tags": ["结构体", "查找", "指针参数"],
    "summary": "把学号与姓名存进结构体数组，按学号查询姓名。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n, q <= 2000`",
        "学号互不相同，范围是 `1` 到 `10^9`",
        "姓名只含大小写英文字母，长度不超过 19",
        "被查询的学号可能不存在",
    ],
    "out_of_scope": [
        "保证初始学号不重复",
        "不需要按学号排序，顺序查找即可",
        "查询数量 q 与 n 同量级，O(nq) 可以接受",
    ],
    "hints": [
        "定义 `typedef struct { int id; char name[20]; } Student;`",
        "把查找写成一个函数，例如 `const char *find_name(const Student *arr, int n, int id)`",
        "找不到时返回 `NULL`，调用处判断后输出 `NOT FOUND`",
    ],
    "scales": ["样例（n = 3）", "n = q = 1（查不到 / 查得到）", "n、q ≤ 20 的随机数据",
               "n、q = 1000 与 2000 的随机数据", "n、q = 2000（全部命中）"],
    "samples": [
        {"input": "3\n1001 Amy\n1002 Bob\n1003 Cid\n4\n1002\n9999\n1001\n1003\n",
         "output": "Bob\nNOT FOUND\nAmy\nCid\n"},
    ],
    "statement": r"""
## 题目描述

学校有一份学生名单，给出每名学生的学号和姓名，然后回答若干次查询：某个学号对应谁？

如果学号不存在，输出 `NOT FOUND`。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行一个学号和一个姓名。

接下来一行一个整数 $q$。

接下来 $q$ 行，每行一个要查询的学号。

## 输出格式

共 $q$ 行，每行是查询到的姓名，或者 `NOT FOUND`。

## 说明

请把查找逻辑封装成一个返回 `const char *` 的函数：找到返回姓名，找不到返回 `NULL`。
""",
    "solution": r"""
#include <stdio.h>
#include <string.h>

typedef struct {
    int id;
    char name[20];
} Student;

const char *find_name(const Student *arr, int n, int id) {
    for (int i = 0; i < n; i++) {
        if (arr[i].id == id) return arr[i].name;
    }
    return NULL;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static Student stu[2005];
    for (int i = 0; i < n; i++) {
        if (scanf("%d %19s", &stu[i].id, stu[i].name) != 2) return 0;
    }
    int q;
    if (scanf("%d", &q) != 1) return 0;
    for (int i = 0; i < q; i++) {
        int id;
        if (scanf("%d", &id) != 1) return 0;
        const char *name = find_name(stu, n, id);
        if (name == NULL) {
            printf("NOT FOUND\n");
        } else {
            printf("%s\n", name);
        }
    }
    return 0;
}
""",
    "gen": r"""
import random
import string


def generate():
    rng = random.Random(105)
    cases = []

    def build(n, q, miss_ratio=0.3):
        ids = rng.sample(range(1, 10 ** 9), n)
        lines = [str(n)]
        for i, sid in enumerate(ids):
            name = "".join(rng.choice(string.ascii_letters) for _ in range(rng.randint(3, 10)))
            lines.append("%d %s" % (sid, name))
        lines.append(str(q))
        for _ in range(q):
            if rng.random() < miss_ratio:
                lines.append(str(rng.randint(1, 10 ** 9)))
            else:
                lines.append(str(rng.choice(ids)))
        return "\n".join(lines) + "\n"

    cases.append(("样例", "3\n1001 Amy\n1002 Bob\n1003 Cid\n4\n1002\n9999\n1001\n1003\n"))
    cases.append(("n=q=1 查不到", build(1, 1, 1.0)))
    cases.append(("n=q=1 查得到", build(1, 1, 0.0)))
    for _ in range(3):
        cases.append(("小规模随机", build(rng.randint(3, 20), rng.randint(3, 20))))
    for _ in range(2):
        cases.append(("中等规模随机", build(1000, 1000)))
    cases.append(("n=q=2000 大量查不到", build(2000, 2000, 0.8)))
    cases.append(("n=q=2000 全部命中", build(2000, 2000, 0.0)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    table = {}
    for i in range(1, n + 1):
        sid, name = lines[i].split()
        table[int(sid)] = name
    q = int(lines[n + 1])
    out = []
    for i in range(q):
        sid = int(lines[n + 2 + i])
        out.append(table.get(sid, "NOT FOUND"))
    return "\n".join(out) + "\n"
""",
}

PROBLEMS = [S01, S02, S03, S04, S05]

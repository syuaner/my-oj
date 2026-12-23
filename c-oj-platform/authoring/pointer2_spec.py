"""指针章节（6-10）：字符串指针、返回指针、指针数组。"""

P06 = {
    "chapter": "pointer",
    "slug": "p06-strcpy-strcat",
    "order": 6,
    "title": "指针版 strcpy 与 strcat",
    "difficulty": 2,
    "tags": ["指针", "字符串", "复制"],
    "summary": "用字符指针逐字节复制和拼接字符串，理解指针自增的写法。",
    "time_limit_ms": 1000,
    "constraints": [
        "两个单词都只含小写字母，长度在 `1` 到 `100` 之间",
        "两个单词用空格分隔，单词内部不含空格",
        "拼接后的长度不超过 200",
    ],
    "out_of_scope": [
        "不需要处理缓冲区溢出，数组开 256 足够",
        "不涉及大小写转换",
        "输入保证只有两个单词",
    ],
    "hints": [
        "`while ((*dst++ = *src++) != '\\0');` 是经典的复制写法",
        "复制完 `dst` 已经指向结尾的 `'\\0'`，正好可以从这里继续拼接",
        "第三次输出可以用自己写的长度函数，不要调用 `strlen`",
    ],
    "scales": ["样例（abc + de）", "单字符与长单词", "随机单词组合", "长度 100 的两个单词",
               "长度 100 且内容相同的单词"],
    "samples": [{"input": "abc de\n", "output": "abc\nabcde\n5\n"}],
    "statement": r"""
## 题目描述

实现 `my_strcpy(char *dst, const char *src)` 和 `my_strcat(char *dst, const char *src)`，然后：

1. 把第一个单词复制到缓冲区并输出；
2. 把第二个单词拼接到缓冲区末尾并输出拼接结果；
3. 输出拼接后的字符串长度。

## 输入格式

一行两个小写单词，用空格分隔。

## 输出格式

共三行：第一个单词、拼接后的字符串、拼接后的长度。

## 说明

不要使用标准库的 `strcpy`、`strcat`、`strlen`，请用指针自己实现。
""",
    "solution": r"""
#include <stdio.h>

char *my_strcpy(char *dst, const char *src) {
    char *start = dst;
    while ((*dst++ = *src++) != '\0') {
        /* 空循环 */
    }
    return start;
}

char *my_strcat(char *dst, const char *src) {
    char *p = dst;
    while (*p != '\0') p++;
    while ((*p++ = *src++) != '\0') {
        /* 空循环 */
    }
    return dst;
}

size_t my_strlen(const char *s) {
    const char *p = s;
    while (*p != '\0') p++;
    return (size_t)(p - s);
}

int main(void) {
    char s[105], t[105], buf[256];
    if (scanf("%100s %100s", s, t) != 2) return 0;
    my_strcpy(buf, s);
    printf("%s\n", buf);
    my_strcat(buf, t);
    printf("%s\n", buf);
    printf("%zu\n", my_strlen(buf));
    return 0;
}
""",
    "gen": r"""
import random
import string


def word(rng, n):
    return "".join(rng.choice(string.ascii_lowercase) for _ in range(n))


def generate():
    rng = random.Random(206)
    cases = []
    cases.append(("样例", "abc de\n"))
    cases.append(("单字符", "a b\n"))
    cases.append(("相同单词", "xyz xyz\n"))
    for _ in range(4):
        cases.append(("随机单词", "%s %s\n" % (word(rng, rng.randint(1, 20)),
                                            word(rng, rng.randint(1, 20)))))
    cases.append(("长度 100", "%s %s\n" % (word(rng, 100), word(rng, 100))))
    cases.append(("长度 100 相同", "%s %s\n" % ("a" * 100, "a" * 100)))
    cases.append(("一长一短", "%s %s\n" % (word(rng, 100), "z")))
    return cases
""",
    "brute": r"""
def solve(text):
    s, t = text.split()
    joined = s + t
    return "%s\n%s\n%d\n" % (s, joined, len(joined))
""",
}

P07 = {
    "chapter": "pointer",
    "slug": "p07-char-classify",
    "order": 7,
    "title": "字符分类统计",
    "difficulty": 2,
    "tags": ["指针", "字符串", "字符处理"],
    "summary": "用字符指针遍历一行文本，统计字母、数字、空格和其他字符的个数。",
    "time_limit_ms": 1000,
    "constraints": [
        "一行可打印 ASCII 字符，长度在 `1` 到 `10000` 之间",
        "字符只包含大小写字母、数字、空格和常见标点",
        "行末换行符不计入任何一类",
    ],
    "out_of_scope": [
        "不会出现中文等多字节字符",
        "不会出现制表符或控制字符",
        "不需要处理空行",
    ],
    "hints": [
        "用 `fgets` 读整行，再把末尾的 `'\\n'` 截掉",
        "`isalpha`、`isdigit` 的实参要转成 `unsigned char`，例如 `isalpha((unsigned char)c)`",
        "遍历时用 `const char *p`，遇到 `'\\0'` 结束",
    ],
    "scales": ["样例（混合字符）", "纯字母与纯标点", "含大量空格的文本", "长度 5000 的随机文本",
               "长度 10000 的随机文本"],
    "samples": [{"input": "abc 123 !\n", "output": "3 3 2 1\n"}],
    "statement": r"""
## 题目描述

读入一行文本，统计其中英文字母、数字、空格和其他字符各有多少个。

## 输入格式

一行文本，可能包含空格和标点。

## 输出格式

一行四个整数，依次为字母个数、数字个数、空格个数、其他字符个数，用空格分隔。

## 说明

行末的换行符不计入任何一类。请用字符指针遍历字符串。
""",
    "solution": r"""
#include <stdio.h>
#include <ctype.h>

int main(void) {
    char buf[10005];
    if (fgets(buf, sizeof buf, stdin) == NULL) return 0;

    int letters = 0, digits = 0, spaces = 0, others = 0;
    for (const char *p = buf; *p != '\0' && *p != '\n'; p++) {
        unsigned char c = (unsigned char)*p;
        if (isalpha(c)) letters++;
        else if (isdigit(c)) digits++;
        else if (c == ' ') spaces++;
        else others++;
    }
    printf("%d %d %d %d\n", letters, digits, spaces, others);
    return 0;
}
""",
    "gen": r"""
import random
import string


def random_line(rng, n):
    alphabet = string.ascii_letters + string.digits + " " * 4 + ".,!?;:-_()[]{}"
    return "".join(rng.choice(alphabet) for _ in range(n)) + "\n"


def generate():
    rng = random.Random(207)
    cases = []
    cases.append(("样例", "abc 123 !\n"))
    cases.append(("纯字母", "abcdefghij\n"))
    cases.append(("纯标点", "!@#$%^&*()\n"))
    cases.append(("只有空格", "    \n"))
    for _ in range(3):
        cases.append(("随机文本", random_line(rng, rng.randint(5, 40))))
    cases.append(("长度 5000", random_line(rng, 5000)))
    cases.append(("长度 10000", random_line(rng, 10000)))
    cases.append(("字母数字空格均衡", ("a1 " * 3000) + "\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    line = text.split("\n")[0] if "\n" in text else text
    letters = sum(c.isalpha() and c.isascii() for c in line)
    digits = sum(c.isdigit() and c.isascii() for c in line)
    spaces = line.count(" ")
    others = len(line) - letters - digits - spaces
    return "%d %d %d %d\n" % (letters, digits, spaces, others)
""",
}

P08 = {
    "chapter": "pointer",
    "slug": "p08-max-address",
    "order": 8,
    "title": "返回最大值的地址",
    "difficulty": 2,
    "tags": ["指针", "返回值", "数组"],
    "summary": "让函数返回指向最大元素的指针，再用指针相减得到下标。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 20000`",
        "`-10^9 <= a[i] <= 10^9`",
        "最大值可能重复出现，输出第一次出现的下标",
    ],
    "out_of_scope": [
        "n 不会为 0",
        "下标从 0 开始",
        "不需要输出最小值",
    ],
    "hints": [
        "`int *find_max(int *a, int n)` 返回 `&a[i]`",
        "最大值重复时，只在严格大于时更新指针，这样保留第一次出现的位置",
        "用 `p - a` 得到元素下标（两个同类型指针相减的结果是元素个数）",
    ],
    "scales": ["样例（有重复最大值）", "n = 1 与全负数", "小规模随机", "n = 10000 的随机数据",
               "n = 20000 且最大值集中在开头"],
    "samples": [{"input": "6\n3 7 7 2 9 9\n", "output": "9 4\n"}],
    "statement": r"""
## 题目描述

读入一个数组，求最大值，并输出它第一次出现的下标。

要求把「查找最大值」写成一个返回 `int *` 的函数；主函数通过返回的指针取得最大值和下标。

## 输入格式

第一行一个整数 $n$。

第二行 $n$ 个整数。

## 输出格式

一行两个整数：最大值和它第一次出现的下标（下标从 0 开始）。

## 说明

请用指针相减 `p - a` 计算下标，而不是在函数里额外返回一个下标。
""",
    "solution": r"""
#include <stdio.h>

int *find_max(int *a, int n) {
    int *best = a;
    for (int *p = a + 1; p < a + n; p++) {
        if (*p > *best) best = p;
    }
    return best;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static int a[20005];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    int *p = find_max(a, n);
    printf("%d %d\n", *p, (int)(p - a));
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(208)

    def block(n, lo=-10 ** 9, hi=10 ** 9):
        vals = [rng.randint(lo, hi) for _ in range(n)]
        return "%d\n%s\n" % (n, " ".join(map(str, vals)))

    cases = []
    cases.append(("样例", "6\n3 7 7 2 9 9\n"))
    cases.append(("n=1", "1\n-5\n"))
    cases.append(("全负数", "4\n-1 -9 -3 -2\n"))
    for _ in range(3):
        cases.append(("小规模随机", block(rng.randint(2, 20))))
    cases.append(("n=10000", block(10000)))
    cases.append(("n=20000", block(20000)))
    vals = ["1000000000"] * 1000 + [str(rng.randint(-10 ** 9, 10 ** 8)) for _ in range(19000)]
    cases.append(("最大值集中在开头", "20000\n" + " ".join(vals) + "\n"))
    cases.append(("最大值在末尾", "20\n" + " ".join(str(i) for i in range(20)) + "\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = list(map(int, lines[1].split()))[:n]
    m = max(vals)
    return "%d %d\n" % (m, vals.index(m))
""",
}

P09 = {
    "chapter": "pointer",
    "slug": "p09-atoi",
    "order": 9,
    "title": "指针版 atoi",
    "difficulty": 3,
    "tags": ["指针", "字符串", "数字解析"],
    "summary": "用字符指针解析带符号整数，处理前导零和正负号。",
    "time_limit_ms": 1000,
    "constraints": [
        "输入是 `[+-]?[0-9]+` 形式的整数串，长度不超过 12",
        "整数绝对值不超过 `10^9`",
        "允许前导零，例如 `-0007`",
    ],
    "out_of_scope": [
        "不需要处理小数点、科学计数法或前导空格",
        "不会溢出 int",
        "只有一个整数串，不含其他字符",
    ],
    "hints": [
        "先处理符号：`if (*s == '+' || *s == '-')`，记录符号后 `s++`",
        "`val = val * 10 + (*s - '0')`",
        "循环条件是 `*s >= '0' && *s <= '9'`，遇到非数字就停",
    ],
    "scales": ["样例（+42 与 -0007）", "零与单个数字", "带前导零的数", "随机 32 位整数",
               "±10^9 的边界值"],
    "samples": [
        {"input": "+42\n", "output": "42\n"},
        {"input": "-0007\n", "output": "-7\n"},
    ],
    "statement": r"""
## 题目描述

实现一个 `int my_atoi(const char *s)`，把十进制字符串转换成整数，然后输出转换结果。

## 输入格式

一行一个整数串，可能带有 `+` 或 `-` 前缀，也可能有前导零。

## 输出格式

一行一个整数。

## 说明

不要调用 `atoi` 或 `sscanf`，请用字符指针逐位转换。
""",
    "solution": r"""
#include <stdio.h>

int my_atoi(const char *s) {
    int sign = 1;
    if (*s == '+' || *s == '-') {
        if (*s == '-') sign = -1;
        s++;
    }
    long long val = 0;
    while (*s >= '0' && *s <= '9') {
        val = val * 10 + (*s - '0');
        s++;
    }
    return (int)(sign * val);
}

int main(void) {
    char buf[32];
    if (scanf("%31s", buf) != 1) return 0;
    printf("%d\n", my_atoi(buf));
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(209)
    cases = []
    cases.append(("样例 1", "+42\n"))
    cases.append(("样例 2", "-0007\n"))
    cases.append(("零", "0\n"))
    cases.append(("负零", "-0\n"))
    cases.append(("前导零", "000123\n"))
    for _ in range(3):
        v = rng.randint(-10 ** 9, 10 ** 9)
        cases.append(("随机整数", "%d\n" % v))
    cases.append(("正边界", "+1000000000\n"))
    cases.append(("负边界", "-1000000000\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    return "%d\n" % int(text.strip())
""",
}

P10 = {
    "chapter": "pointer",
    "slug": "p10-sort-pointer-array",
    "order": 10,
    "title": "指针数组排序字符串",
    "difficulty": 3,
    "tags": ["指针", "指针数组", "qsort", "字符串"],
    "summary": "用 char* 数组保存字符串，通过交换指针完成字典序排序。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 2000`",
        "每个单词只含小写字母，长度不超过 20",
        "单词可能重复",
        "按字典序从小到大输出",
    ],
    "out_of_scope": [
        "不区分大小写，全部是小写字母",
        "重复单词保持相邻输出即可，不要求稳定排序",
        "不需要输出单词长度",
    ],
    "hints": [
        "`char **words = malloc(n * sizeof(char *));`，每个元素再单独 `malloc`",
        "`qsort` 的比较函数收到的是「指向 char* 的指针」，要写成 `*(char *const *)a`",
        "也可以自己写选择排序，交换的是指针而不是字符串内容",
    ],
    "scales": ["样例（4 个单词）", "n = 1 与全部相同", "n ≤ 20 的随机单词",
               "n = 1000 的随机单词", "n = 2000 的随机单词"],
    "samples": [
        {"input": "4\npear\napple\nzoo\nbanana\n",
         "output": "apple\nbanana\npear\nzoo\n"},
    ],
    "statement": r"""
## 题目描述

读入 $n$ 个单词，按字典序从小到大排序后逐行输出。

要求用 `char *` 数组保存每个单词，排序时只交换指针。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行一个小写单词。

## 输出格式

共 $n$ 行，按字典序升序输出所有单词。

## 说明

可以使用 `qsort`，也可以自己实现排序；注意比较函数需要把 `const void *` 转成 `char *const *`。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int cmp(const void *pa, const void *pb) {
    const char *a = *(char *const *)pa;
    const char *b = *(char *const *)pb;
    return strcmp(a, b);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    char **words = malloc(sizeof(char *) * (size_t)n);
    if (words == NULL) return 0;
    for (int i = 0; i < n; i++) {
        words[i] = malloc(24);
        if (words[i] == NULL) return 0;
        if (scanf("%23s", words[i]) != 1) return 0;
    }
    qsort(words, (size_t)n, sizeof(char *), cmp);
    for (int i = 0; i < n; i++) {
        printf("%s\n", words[i]);
    }
    for (int i = 0; i < n; i++) free(words[i]);
    free(words);
    return 0;
}
""",
    "gen": r"""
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
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    words = sorted(lines[1:1 + n])
    return "\n".join(words) + "\n"
""",
}

PROBLEMS = [P06, P07, P08, P09, P10]

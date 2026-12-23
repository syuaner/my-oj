"""指针章节（16-20）：二级指针、void*、字符串扫描。"""

P16 = {
    "chapter": "pointer",
    "slug": "p16-swap-string-pointers",
    "order": 16,
    "title": "用二级指针交换字符串",
    "difficulty": 3,
    "tags": ["指针", "二级指针", "指针数组"],
    "summary": "只交换 char* 指针就能重排单词顺序，体会二级指针的作用。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 2000`，`1 <= m <= 2000`",
        "单词只含小写字母，长度不超过 20",
        "操作 `i j` 的下标从 1 开始，且 `1 <= i, j <= n`",
    ],
    "out_of_scope": [
        "不需要处理越界下标",
        "i 可以等于 j，此时相当于没有变化",
        "不需要输出操作过程",
    ],
    "hints": [
        "`char **words` 里每个元素是一个 `char *`",
        "`void swap_ptr(char **a, char **b)` 交换的是两个 `char *` 的值",
        "调用 `swap_ptr(&words[i], &words[j])`，注意取地址得到 `char **`",
    ],
    "scales": ["样例（两次交换）", "n = 1 与 i = j", "n、m ≤ 20 的随机操作",
               "n = m = 1000 的随机操作", "n = m = 2000 的随机操作"],
    "samples": [
        {"input": "3\none\ntwo\nthree\n2\n1 3\n2 3\n",
         "output": "three\none\ntwo\n"},
    ],
    "statement": r"""
## 题目描述

读入 $n$ 个单词，再执行 $m$ 次操作，每次交换两个位置上的单词。

要求用 `char *` 数组保存单词，交换时只交换指针，不复制字符串内容。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行一个单词。

接下来一行一个整数 $m$。

接下来 $m$ 行，每行两个整数 $i$、$j$，表示交换第 $i$ 个和第 $j$ 个单词（下标从 1 开始）。

## 输出格式

共 $n$ 行，表示所有操作结束后的单词顺序。

## 说明

请写一个 `void swap_ptr(char **a, char **b)`，感受二级指针如何修改「指针数组里的指针」。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

void swap_ptr(char **a, char **b) {
    char *tmp = *a;
    *a = *b;
    *b = tmp;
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
    int m;
    if (scanf("%d", &m) != 1) return 0;
    for (int k = 0; k < m; k++) {
        int i, j;
        if (scanf("%d %d", &i, &j) != 2) return 0;
        swap_ptr(&words[i - 1], &words[j - 1]);
    }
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


def word(rng):
    return "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(1, 12)))


def build(rng, n, m):
    lines = [str(n)]
    words = [word(rng) for _ in range(n)]
    lines.extend(words)
    lines.append(str(m))
    for _ in range(m):
        lines.append("%d %d" % (rng.randint(1, n), rng.randint(1, n)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(216)
    cases = []
    cases.append(("样例", "3\none\ntwo\nthree\n2\n1 3\n2 3\n"))
    cases.append(("n=1", "1\nsolo\n1\n1 1\n"))
    cases.append(("i = j", "3\na\nb\nc\n3\n1 1\n2 2\n3 3\n"))
    for _ in range(3):
        cases.append(("小规模随机", build(rng, rng.randint(2, 20), rng.randint(3, 20))))
    cases.append(("n=m=1000", build(rng, 1000, 1000)))
    cases.append(("n=2000 m=2000", build(rng, 2000, 2000)))
    cases.append(("n=2000 单字符", "2000\n" + "\n".join("a" for _ in range(2000)) + "\n2000\n"
                  + "\n".join("%d %d" % (rng.randint(1, 2000), rng.randint(1, 2000))
                              for _ in range(2000)) + "\n"))
    letters = [chr(97 + i // 26) + chr(97 + i % 26) for i in range(50)]
    cases.append(("n=50 交换相邻", "50\n" + "\n".join(letters) + "\n25\n"
                  + "\n".join("%d %d" % (i, i + 1) for i in range(1, 26)) + "\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    words = list(lines[1:1 + n])
    m = int(lines[1 + n])
    for k in range(m):
        i, j = map(int, lines[2 + n + k].split())
        words[i - 1], words[j - 1] = words[j - 1], words[i - 1]
    return "\n".join(words) + "\n"
""",
}

P17 = {
    "chapter": "pointer",
    "slug": "p17-generic-swap",
    "order": 17,
    "title": "void* 通用交换",
    "difficulty": 4,
    "tags": ["指针", "void指针", "内存"],
    "summary": "用 void* 和字节指针交换任意类型的数据，理解「类型擦除」。",
    "time_limit_ms": 1000,
    "constraints": [
        "第一行是类型 `i`（int）或 `d`（double）和元素个数 `1 <= n <= 1000`",
        "int 元素的绝对值不超过 `10^9`；double 元素最多两位小数，绝对值不超过 `10^6`",
        "第三行 `i j` 从 1 开始，`1 <= i, j <= n`",
        "double 输出保留两位小数",
    ],
    "out_of_scope": [
        "不需要处理结构体或字符串",
        "i 可以等于 j",
        "不需要检查内存对齐",
    ],
    "hints": [
        "`void swap_bytes(void *a, void *b, size_t size)`",
        "把 `void *` 转成 `unsigned char *`，逐字节交换",
        "调用时传 `&arr[i]`、`&arr[j]` 和 `sizeof(arr[0])`；`sizeof(void)` 是非法的",
    ],
    "scales": ["样例（int）", "double 数据", "负 int 与 i = j", "随机 int 数据",
               "随机 double 与 1000 个元素"],
    "samples": [
        {"input": "i 5\n10 20 30 40 50\n2 4\n",
         "output": "10 40 30 20 50\n"},
    ],
    "statement": r"""
## 题目描述

实现一个不关心元素类型的交换函数：

```c
void swap_bytes(void *a, void *b, size_t size);
```

读入一个数组和两个下标，用这个函数交换对应元素后输出整个数组。

## 输入格式

第一行一个字符（`i` 或 `d`）和一个整数 $n$，表示元素类型和个数。

第二行 $n$ 个数值。

第三行两个整数 $i$、$j$（从 1 开始）。

## 输出格式

一行 $n$ 个数值，表示交换后的数组。若类型是 `d`，每个数保留两位小数。

## 说明

关键点：`void *` 不能直接解引用，需要先转成字节指针；交换多少字节由调用者通过 `size` 传入。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void swap_bytes(void *a, void *b, size_t size) {
    unsigned char *pa = (unsigned char *)a;
    unsigned char *pb = (unsigned char *)b;
    for (size_t i = 0; i < size; i++) {
        unsigned char tmp = pa[i];
        pa[i] = pb[i];
        pb[i] = tmp;
    }
}

int main(void) {
    char type;
    int n;
    if (scanf(" %c %d", &type, &n) != 2) return 0;

    static int ints[1005];
    static double doubles[1005];
    if (type == 'i') {
        for (int i = 0; i < n; i++) scanf("%d", &ints[i]);
    } else {
        for (int i = 0; i < n; i++) scanf("%lf", &doubles[i]);
    }

    int i, j;
    if (scanf("%d %d", &i, &j) != 2) return 0;
    i--;
    j--;

    if (type == 'i') {
        swap_bytes(&ints[i], &ints[j], sizeof(int));
        for (int k = 0; k < n; k++) {
            printf("%d%c", ints[k], k + 1 == n ? '\n' : ' ');
        }
    } else {
        swap_bytes(&doubles[i], &doubles[j], sizeof(double));
        for (int k = 0; k < n; k++) {
            printf("%.2f%c", doubles[k], k + 1 == n ? '\n' : ' ');
        }
    }
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(217)

    def int_case(n, lo=-1000, hi=1000):
        vals = [rng.randint(lo, hi) for _ in range(n)]
        i, j = rng.randint(1, n), rng.randint(1, n)
        return "i %d\n%s\n%d %d\n" % (n, " ".join(map(str, vals)), i, j)

    def dbl_case(n):
        vals = ["%.2f" % (rng.randint(-10 ** 6, 10 ** 6) / 100.0) for _ in range(n)]
        i, j = rng.randint(1, n), rng.randint(1, n)
        return "d %d\n%s\n%d %d\n" % (n, " ".join(vals), i, j)

    cases = []
    cases.append(("样例（int）", "i 5\n10 20 30 40 50\n2 4\n"))
    cases.append(("double 数据", "d 4\n1.25 -3.50 0.00 8.75\n1 4\n"))
    cases.append(("负 int 与 i=j", "i 3\n-9 -8 -7\n2 2\n"))
    for _ in range(3):
        cases.append(("随机 int", int_case(rng.randint(2, 20))))
    for _ in range(2):
        cases.append(("随机 double", dbl_case(rng.randint(2, 20))))
    cases.append(("1000 个 int", int_case(1000, -10 ** 9, 10 ** 9)))
    cases.append(("1000 个 double", dbl_case(1000)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    typ, n = lines[0].split()
    n = int(n)
    if typ == "i":
        vals = list(map(int, lines[1].split()))[:n]
    else:
        vals = [float(x) for x in lines[1].split()[:n]]
    i, j = map(int, lines[2].split())
    vals[i - 1], vals[j - 1] = vals[j - 1], vals[i - 1]
    if typ == "i":
        return " ".join(map(str, vals)) + "\n"
    return " ".join("%.2f" % v for v in vals) + "\n"
""",
}

P18 = {
    "chapter": "pointer",
    "slug": "p18-split-words",
    "order": 18,
    "title": "拆分句子",
    "difficulty": 3,
    "tags": ["指针", "字符串", "单词拆分"],
    "summary": "用字符指针扫描一行句子，把每个单词单独输出，并统计个数。",
    "time_limit_ms": 1000,
    "constraints": [
        "一行句子，由小写字母单词组成，单词之间恰好一个空格",
        "句子长度在 `3` 到 `10000` 之间，不含前导或尾随空格",
        "单词数量不超过 2000",
    ],
    "out_of_scope": [
        "不会出现连续多个空格",
        "不涉及标点符号",
        "不需要处理大小写转换",
    ],
    "hints": [
        "读完一行后用 `char *p` 从左到右扫描",
        "遇到非空格就开始一个新单词，遇到空格或 `'\\0'` 就结束当前单词",
        "可以边扫描边 `putchar`，也可以把空格临时改成 `'\\0'` 再整体输出",
    ],
    "scales": ["样例（4 个单词）", "单个单词与两个单词", "随机短句", "长度 5000 的句子",
               "长度 10000 的句子"],
    "samples": [{"input": "hello world from c\n", "output": "4\nhello\nworld\nfrom\nc\n"}],
    "statement": r"""
## 题目描述

读入一行由小写单词和单个空格组成的句子，按顺序输出：

1. 单词个数；
2. 每个单词单独一行。

## 输入格式

一行句子。

## 输出格式

第一行一个整数，表示单词个数；接下来每行一个单词。

## 说明

建议不要使用 `strtok`，而是自己用字符指针扫描：遇到非空格字符就开始一个新单词，遇到空格或字符串末尾就结束当前单词。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    char buf[10005];
    if (fgets(buf, sizeof buf, stdin) == NULL) return 0;

    int count = 0;
    const char *p = buf;
    while (*p != '\0' && *p != '\n') {
        if (*p != ' ') {
            count++;
            while (*p != '\0' && *p != '\n' && *p != ' ') p++;
        } else {
            p++;
        }
    }
    printf("%d\n", count);

    p = buf;
    while (*p != '\0' && *p != '\n') {
        if (*p != ' ') {
            const char *start = p;
            while (*p != '\0' && *p != '\n' && *p != ' ') p++;
            fwrite(start, 1, (size_t)(p - start), stdout);
            putchar('\n');
        } else {
            p++;
        }
    }
    return 0;
}
""",
    "gen": r"""
import random
import string


def sentence(rng, words, max_len=10):
    return " ".join("".join(rng.choice(string.ascii_lowercase)
                            for _ in range(rng.randint(1, max_len))) for _ in range(words)) + "\n"


def fitted(rng, target, max_len=10):
    # 生成总长度不超过 target 的句子
    words = []
    total = 0
    while True:
        word = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(1, max_len)))
        add = len(word) + (1 if words else 0)
        if words and total + add > target:
            break
        words.append(word)
        total += add
    return " ".join(words) + "\n"


def generate():
    rng = random.Random(218)
    cases = []
    cases.append(("样例", "hello world from c\n"))
    cases.append(("单个单词", "abc\n"))
    cases.append(("两个单词", "a b\n"))
    for _ in range(3):
        cases.append(("随机短句", sentence(rng, rng.randint(1, 20))))
    cases.append(("长度约 5000", fitted(rng, 5000)))
    cases.append(("长度 10000", fitted(rng, 10000)))
    cases.append(("2000 个单词", sentence(rng, 2000, 3)))
    cases.append(("单词长度悬殊", "a " * 500 + "abcdefghij\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    line = text.rstrip("\n")
    words = line.split(" ")
    return "%d\n%s\n" % (len(words), "\n".join(words))
""",
}

P19 = {
    "chapter": "pointer",
    "slug": "p19-longest-word",
    "order": 19,
    "title": "最长的单词",
    "difficulty": 3,
    "tags": ["指针", "字符串", "扫描"],
    "summary": "扫描句子找出最长的单词，长度相同时取最先出现的那个。",
    "time_limit_ms": 1000,
    "constraints": [
        "一行句子，单词之间恰好一个空格，长度在 `1` 到 `10000` 之间",
        "单词只含小写字母，单个单词长度不超过 100",
        "长度相同时输出最先出现的单词",
    ],
    "out_of_scope": [
        "不涉及标点、数字或大小写",
        "不需要处理空句子",
        "不需要输出单词的位置",
    ],
    "hints": [
        "用 `start` 和 `p` 两个指针划出当前单词的区间",
        "长度用 `p - start` 计算，与 `best_len` 比较时用严格大于",
        "找到更长的单词时，保存起始指针和长度；最后按长度输出",
    ],
    "scales": ["样例（最长单词唯一）", "长度相同取第一个", "随机短句", "长度 5000 的句子",
               "长度 10000 的句子"],
    "samples": [{"input": "i love programming\n", "output": "programming 11\n"}],
    "statement": r"""
## 题目描述

读入一行由小写单词和单个空格组成的句子，输出其中最长的单词以及它的长度。

如果有多个单词长度相同，输出最先出现的那个。

## 输入格式

一行句子。

## 输出格式

一行，输出最长单词和它的长度，中间用一个空格分隔。

## 说明

请用字符指针标记每个单词的起止位置，不要额外为每个单词申请内存。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    char buf[10005];
    if (fgets(buf, sizeof buf, stdin) == NULL) return 0;

    const char *p = buf;
    const char *best_start = buf;
    int best_len = 0;
    while (*p != '\0' && *p != '\n') {
        if (*p != ' ') {
            const char *start = p;
            while (*p != '\0' && *p != '\n' && *p != ' ') p++;
            int len = (int)(p - start);
            if (len > best_len) {
                best_len = len;
                best_start = start;
            }
        } else {
            p++;
        }
    }
    fwrite(best_start, 1, (size_t)best_len, stdout);
    printf(" %d\n", best_len);
    return 0;
}
""",
    "gen": r"""
import random
import string


def sentence(rng, words, max_len=10):
    return " ".join("".join(rng.choice(string.ascii_lowercase)
                            for _ in range(rng.randint(1, max_len))) for _ in range(words)) + "\n"


def fitted(rng, target, max_len=10):
    words = []
    total = 0
    while True:
        word = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(1, max_len)))
        add = len(word) + (1 if words else 0)
        if words and total + add > target:
            break
        words.append(word)
        total += add
    return " ".join(words) + "\n"


def generate():
    rng = random.Random(219)
    cases = []
    cases.append(("样例", "i love programming\n"))
    cases.append(("单词长度相同", "ab cd ef\n"))
    cases.append(("只有一个单词", "single\n"))
    for _ in range(3):
        cases.append(("随机短句", sentence(rng, rng.randint(1, 30))))
    cases.append(("长度约 5000", fitted(rng, 5000)))
    cases.append(("长度 10000", fitted(rng, 10000)))
    cases.append(("最长单词在最后", "a bb ccc dddd\n"))
    cases.append(("多个最长并列", "aa bb cc dd\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    words = text.rstrip("\n").split(" ")
    best = words[0]
    for w in words[1:]:
        if len(w) > len(best):
            best = w
    return "%s %d\n" % (best, len(best))
""",
}

P20 = {
    "chapter": "pointer",
    "slug": "p20-rle",
    "order": 20,
    "title": "字符串压缩（RLE）",
    "difficulty": 3,
    "tags": ["指针", "字符串", "游程编码"],
    "summary": "统计连续相同字符的个数，实现最基础的游程编码。",
    "time_limit_ms": 1000,
    "constraints": [
        "字符串只含小写字母，长度在 `1` 到 `100000` 之间",
        "每个连续段都要写成「字符 + 数量」，即使数量为 1 也要写",
        "压缩结果长度不超过 200000",
    ],
    "out_of_scope": [
        "不需要处理数字或空格",
        "不需要解压缩",
        "不需要把结果存进新数组，直接输出也可以",
    ],
    "hints": [
        "用两个指针：`start` 标记当前段开头，`p` 向后找到第一个不同的字符",
        "段长度是 `p - start`，输出 `*start` 和这个长度",
        "输出时用 `%c%d`，数量为 1 也要输出",
    ],
    "scales": ["样例（aaabbc）", "单字符与全相同", "交替字符", "长度 50000 的随机字符串",
               "长度 100000 的随机字符串"],
    "samples": [{"input": "aaabbc\n", "output": "a3b2c1\n"}],
    "statement": r"""
## 题目描述

实现最简单的字符串压缩：把连续相同的字符写成「字符 + 出现次数」。

例如 `aaabbc` 压缩为 `a3b2c1`。

## 输入格式

一行小写字母组成的字符串。

## 输出格式

一行，表示压缩后的字符串。

## 说明

数量为 1 时也要写出来（`a1`），这样压缩结果可以唯一还原。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    static char buf[100005];
    if (scanf("%100000s", buf) != 1) return 0;
    const char *p = buf;
    while (*p != '\0') {
        const char *start = p;
        while (*p != '\0' && *p == *start) p++;
        printf("%c%d", *start, (int)(p - start));
    }
    putchar('\n');
    return 0;
}
""",
    "gen": r"""
import random
import string


def generate():
    rng = random.Random(220)
    cases = []
    cases.append(("样例", "aaabbc\n"))
    cases.append(("单字符", "a\n"))
    cases.append(("全部相同", "a" * 50 + "\n"))
    cases.append(("交替字符", "ab" * 20 + "\n"))
    cases.append(("长连续段", "a" * 1000 + "b" * 1000 + "\n"))
    for _ in range(2):
        cases.append(("随机字符串", "".join(rng.choice(string.ascii_lowercase)
                                          for _ in range(rng.randint(100, 1000))) + "\n"))
    cases.append(("长度 50000", "".join(rng.choice("abcde") for _ in range(50000)) + "\n"))
    cases.append(("长度 100000 随机", "".join(rng.choice(string.ascii_lowercase)
                                            for _ in range(100000)) + "\n"))
    cases.append(("长度 100000 全相同", "z" * 100000 + "\n"))
    return cases
""",
    "brute": r"""
import itertools


def solve(text):
    s = text.strip()
    out = []
    for ch, group in itertools.groupby(s):
        out.append("%s%d" % (ch, len(list(group))))
    return "".join(out) + "\n"
""",
}

PROBLEMS = [P16, P17, P18, P19, P20]

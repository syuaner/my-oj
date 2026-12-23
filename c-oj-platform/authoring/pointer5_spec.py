"""指针章节（21-25）：递归指针、二分、字符串原地操作、字节指针、双指针归并。"""

P21 = {
    "chapter": "pointer",
    "slug": "p21-quicksort",
    "order": 21,
    "title": "指针版快速排序",
    "difficulty": 4,
    "tags": ["指针", "递归", "快速排序"],
    "summary": "用 int* 界定递归区间，手写一份快速排序。",
    "time_limit_ms": 1500,
    "constraints": [
        "`1 <= n <= 20000`",
        "`-10^9 <= a[i] <= 10^9`",
        "数据保证随机性较好，不会刻意构造让固定基准退化的情况",
    ],
    "out_of_scope": [
        "不需要处理 n = 0",
        "不要求稳定排序",
        "输出为一行，末尾空格不影响判题",
    ],
    "hints": [
        "函数写成 `void quick_sort(int *left, int *right)`，处理左闭右开区间 `[left, right)`",
        "选中间元素作基准，双指针 i、j 相向移动，遇到逆序就交换",
        "递归调用 `quick_sort(left, j)` 和 `quick_sort(i, right)`，注意边界不要死循环",
    ],
    "scales": ["样例（n = 6）", "n = 1 与全部相同", "n ≤ 20 的随机数据",
               "n = 10000 的随机数据", "n = 20000 的随机 / 已排序数据"],
    "samples": [{"input": "6\n3 1 4 1 5 9\n", "output": "1 1 3 4 5 9\n"}],
    "statement": r"""
## 题目描述

读入 $n$ 个整数，用快速排序把它们从小到大排好并输出。

要求用 `int *` 表示递归区间，不要使用 `qsort`。

## 输入格式

第一行一个整数 $n$。

第二行 $n$ 个整数。

## 输出格式

一行 $n$ 个整数，按升序排列。

## 说明

基准元素建议取区间中点，这样对已经有序的数据也不会退化得太厉害。
""",
    "solution": r"""
#include <stdio.h>

void swap(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

void quick_sort(int *left, int *right) {
    if (right - left <= 1) return;
    int *i = left;
    int *j = right - 1;
    int pivot = *(left + (right - left) / 2);
    while (i <= j) {
        while (*i < pivot) i++;
        while (*j > pivot) j--;
        if (i <= j) {
            swap(i, j);
            i++;
            j--;
        }
    }
    quick_sort(left, j + 1);
    quick_sort(i, right);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static int a[20005];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    quick_sort(a, a + n);
    for (int i = 0; i < n; i++) {
        printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(221)
    cases = []
    cases.append(("样例", "6\n3 1 4 1 5 9\n"))
    cases.append(("n=1", "1\n-5\n"))
    cases.append(("全部相同", block([7] * 50)))
    for _ in range(3):
        cases.append(("小规模随机", block([rng.randint(-10 ** 9, 10 ** 9)
                                       for _ in range(rng.randint(5, 30))])))
    cases.append(("n=10000 随机", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)])))
    cases.append(("n=20000 随机", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)])))
    cases.append(("n=20000 已升序", block(list(range(20000)))))
    cases.append(("n=20000 已降序", block(list(range(20000, 0, -1)))))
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

P22 = {
    "chapter": "pointer",
    "slug": "p22-binary-search",
    "order": 22,
    "title": "指针区间二分查找",
    "difficulty": 3,
    "tags": ["指针", "二分查找", "指针相减"],
    "summary": "用两个指针夹出查找区间，返回目标第一次出现的下标。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n, q <= 20000`",
        "数组按非递减顺序给出",
        "`-10^9 <= a[i], x <= 10^9`",
        "查询的值可能不存在；存在重复时要返回第一次出现的下标",
    ],
    "out_of_scope": [
        "数组保证有序，不需要自己排序",
        "下标从 0 开始，找不到输出 -1",
        "不需要输出查找次数",
    ],
    "hints": [
        "`const int *lo = a, *hi = a + n;` 表示左闭右开区间",
        "`mid = lo + (hi - lo) / 2`，写成指针相加的形式",
        "循环结束时 `lo` 指向第一个不小于 x 的位置；再判断 `*lo == x`",
    ],
    "scales": ["样例（n = 5）", "n = 1 与找不到", "有大量重复值", "n = q = 10000 的随机数据",
               "n = q = 20000，查询命中边界"],
    "samples": [
        {"input": "5 3\n1 3 3 5 9\n3\n4\n9\n",
         "output": "1\n-1\n4\n"},
    ],
    "statement": r"""
## 题目描述

给定一个非递减数组和 $q$ 次查询，每次查询一个值 $x$，输出它在数组中第一次出现的下标；如果不存在，输出 `-1`。

请用两个指针表示二分查找的区间。

## 输入格式

第一行两个整数 $n$、$q$。

第二行 $n$ 个整数，按非递减顺序给出。

接下来 $q$ 行，每行一个整数 $x$。

## 输出格式

共 $q$ 行，每行一个整数，表示答案。

## 说明

直接找到 `x` 就返回可能不是第一次出现的位置；建议找「第一个大于等于 x 的位置」。
""",
    "solution": r"""
#include <stdio.h>

int lower_bound_index(const int *a, int n, int x) {
    const int *lo = a;
    const int *hi = a + n;
    while (lo < hi) {
        const int *mid = lo + (hi - lo) / 2;
        if (*mid < x) lo = mid + 1;
        else hi = mid;
    }
    if (lo < a + n && *lo == x) return (int)(lo - a);
    return -1;
}

int main(void) {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    static int a[20005];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    for (int i = 0; i < q; i++) {
        int x;
        if (scanf("%d", &x) != 1) return 0;
        printf("%d\n", lower_bound_index(a, n, x));
    }
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(222)
    cases = []
    cases.append(("样例", "5 3\n1 3 3 5 9\n3\n4\n9\n"))

    def random_case(n, q, distinct=False, lo=-100, hi=100):
        vals = sorted(rng.randint(lo, hi) for _ in range(n))
        if distinct:
            vals = sorted(rng.sample(range(lo, hi), n))
        lines = ["%d %d" % (n, q), " ".join(map(str, vals))]
        for _ in range(q):
            r = rng.random()
            if r < 0.5:
                x = rng.choice(vals)
            elif r < 0.75:
                x = vals[0]
            else:
                x = rng.randint(lo - 50, hi + 50)
            lines.append(str(x))
        return "\n".join(lines) + "\n"

    cases.append(("n=1 找不到", "1 2\n5\n3\n5\n"))
    cases.append(("全部相同", random_case(50, 10, lo=7, hi=7)))
    for _ in range(3):
        cases.append(("小规模随机", random_case(rng.randint(5, 30), 20)))
    cases.append(("n=q=10000 随机", random_case(10000, 10000, lo=-10000, hi=10000)))
    cases.append(("n=q=20000 无重复", random_case(20000, 20000, distinct=True, lo=-20000, hi=20000)))
    cases.append(("n=q=20000 大量重复", random_case(20000, 20000, lo=0, hi=10)))
    cases.append(("查询边界值", "5 5\n-1000000000 -1 0 1 1000000000\n"
                  "-1000000000\n1000000000\n0\n-2\n2\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n, q = map(int, lines[0].split())
    vals = list(map(int, lines[1].split()))[:n]
    out = []
    for i in range(q):
        x = int(lines[2 + i])
        try:
            out.append(str(vals.index(x)))
        except ValueError:
            out.append("-1")
    return "\n".join(out) + "\n"
""",
}

P23 = {
    "chapter": "pointer",
    "slug": "p23-reverse-words",
    "order": 23,
    "title": "反转单词顺序",
    "difficulty": 4,
    "tags": ["指针", "字符串", "原地反转"],
    "summary": "先整体反转再逐词反转，用指针原地完成单词顺序的倒置。",
    "time_limit_ms": 1000,
    "constraints": [
        "一行句子，由小写单词组成，单词之间恰好一个空格",
        "句子长度在 `1` 到 `10000` 之间，不含前导或尾随空格",
        "输出时单词之间恰好一个空格",
    ],
    "out_of_scope": [
        "不需要处理连续空格",
        "不涉及标点",
        "可以额外使用 O(1) 的临时变量，不要求严格原地",
    ],
    "hints": [
        "先写 `reverse_range(char *l, char *r)` 反转左闭右开区间",
        "整体反转后，原来单词的顺序反了，但每个单词内部也反了",
        "再扫描一遍，把每个单词单独反转回来",
    ],
    "scales": ["样例（3 个单词）", "单个单词与两个单词", "随机短句", "长度 5000 的句子",
               "长度 10000 的句子"],
    "samples": [{"input": "hello world c\n", "output": "c world hello\n"}],
    "statement": r"""
## 题目描述

读入一行由小写单词组成的句子，把单词的顺序整个倒过来输出，单词内部字符顺序不变。

## 输入格式

一行句子。

## 输出格式

一行，单词顺序反转后的句子。

## 说明

推荐做法：先把整个字符串反转，再逐个把单词反转回来。请用字符指针完成。
""",
    "solution": r"""
#include <stdio.h>
#include <string.h>

void reverse_range(char *left, char *right) {
    right--;
    while (left < right) {
        char t = *left;
        *left = *right;
        *right = t;
        left++;
        right--;
    }
}

int main(void) {
    static char buf[10005];
    if (fgets(buf, sizeof buf, stdin) == NULL) return 0;
    size_t len = strlen(buf);
    if (len > 0 && buf[len - 1] == '\n') {
        buf[--len] = '\0';
    }
    reverse_range(buf, buf + len);

    char *p = buf;
    while (*p != '\0') {
        char *start = p;
        while (*p != '\0' && *p != ' ') p++;
        reverse_range(start, p);
        if (*p == ' ') p++;
    }
    printf("%s\n", buf);
    return 0;
}
""",
    "gen": r"""
import random
import string


def sentence(rng, words, max_len=10):
    return " ".join("".join(rng.choice(string.ascii_lowercase)
                            for _ in range(rng.randint(1, max_len))) for _ in range(words)) + "\n"


def fitted(rng, target):
    words = []
    total = 0
    while True:
        word = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(1, 10)))
        add = len(word) + (1 if words else 0)
        if words and total + add > target:
            break
        words.append(word)
        total += add
    return " ".join(words) + "\n"


def generate():
    rng = random.Random(223)
    cases = []
    cases.append(("样例", "hello world c\n"))
    cases.append(("单个单词", "onlyone\n"))
    cases.append(("两个单词", "first second\n"))
    for _ in range(3):
        cases.append(("随机短句", sentence(rng, rng.randint(2, 30))))
    cases.append(("长度约 5000", fitted(rng, 5000)))
    cases.append(("长度 10000", fitted(rng, 10000)))
    cases.append(("2000 个单词", sentence(rng, 2000, 3)))
    cases.append(("单字符单词", " ".join(["a"] * 500) + "\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    words = text.rstrip("\n").split(" ")
    return " ".join(reversed(words)) + "\n"
""",
}

P24 = {
    "chapter": "pointer",
    "slug": "p24-popcount",
    "order": 24,
    "title": "字节指针统计 1 的个数",
    "difficulty": 4,
    "tags": ["指针", "位运算", "sizeof"],
    "summary": "把 unsigned int 拆成字节，用 unsigned char* 逐字节统计二进制中 1 的个数。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 1000`",
        "每个整数都是 `0` 到 `2^32 - 1` 之间的无符号整数",
        "评测环境为 64 位 Windows + gcc，`unsigned int` 占 4 字节",
    ],
    "out_of_scope": [
        "不涉及有符号数与负数",
        "不需要考虑不同字节序对结果的影响（统计 1 的个数与字节序无关）",
        "不需要输出二进制字符串",
    ],
    "hints": [
        "`unsigned char *p = (unsigned char *)&x;` 然后用 `p[i]` 访问每个字节",
        "字节个数用 `sizeof x`，不要硬编码 4",
        "统计一个字节里 1 的个数：`b &= b - 1` 每次消掉最低位的 1",
    ],
    "scales": ["样例（几个特殊值）", "0、全 1 与 2 的幂", "小数值与随机 100 个数", "随机 200-1000 个数", "1000 个接近全 1 的数"],
    "samples": [{"input": "3\n0\n7\n4294967295\n", "output": "0\n3\n32\n"}],
    "statement": r"""
## 题目描述

读入 $n$ 个无符号 32 位整数，输出每个数的二进制表示中 1 的个数。

要求把整数当作 `sizeof(unsigned int)` 个字节，用 `unsigned char *` 逐字节统计。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行一个无符号整数。

## 输出格式

共 $n$ 行，每行一个整数，表示对应数字中 1 的个数。

## 说明

提示：`x` 的地址可以转成 `unsigned char *`，这样就能按字节访问它的内存表示。
""",
    "solution": r"""
#include <stdio.h>

int popcount_one_byte(unsigned char b) {
    int count = 0;
    while (b != 0) {
        b &= (unsigned char)(b - 1);
        count++;
    }
    return count;
}

int popcount_uint(unsigned int x) {
    const unsigned char *p = (const unsigned char *)&x;
    int total = 0;
    for (size_t i = 0; i < sizeof x; i++) {
        total += popcount_one_byte(p[i]);
    }
    return total;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    for (int i = 0; i < n; i++) {
        unsigned int x;
        if (scanf("%u", &x) != 1) return 0;
        printf("%d\n", popcount_uint(x));
    }
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(224)
    cases = []
    cases.append(("样例", "3\n0\n7\n4294967295\n"))
    cases.append(("全 1 与全 0", "2\n4294967295\n0\n"))
    cases.append(("2 的幂", "8\n1\n2\n4\n8\n16\n1073741824\n2147483648\n4294967295\n"))
    small = [rng.randint(0, 255) for _ in range(10)]
    cases.append(("小数值", "%d\n%s\n" % (len(small), "\n".join(map(str, small)))))
    for _ in range(2):
        vals = [rng.randint(0, 2 ** 32 - 1) for _ in range(100)]
        cases.append(("随机 100 个", "%d\n%s\n" % (len(vals), "\n".join(map(str, vals)))))
    vals = [rng.randint(0, 2 ** 32 - 1) for _ in range(500)]
    cases.append(("随机 500 个", "%d\n%s\n" % (len(vals), "\n".join(map(str, vals)))))
    vals = [rng.randint(0, 2 ** 32 - 1) for _ in range(200)]
    cases.append(("随机 200 个", "%d\n%s\n" % (len(vals), "\n".join(map(str, vals)))))
    vals = [rng.randint(0, 2 ** 32 - 1) for _ in range(1000)]
    cases.append(("1000 个", "%d\n%s\n" % (len(vals), "\n".join(map(str, vals)))))
    vals = [2 ** 32 - 1 - rng.randint(0, 3) for _ in range(1000)]
    cases.append(("大量接近全 1", "%d\n%s\n" % (len(vals), "\n".join(map(str, vals)))))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    out = [str(bin(int(x) & 0xFFFFFFFF).count("1")) for x in lines[1:1 + n]]
    return "\n".join(out) + "\n"
""",
}

P25 = {
    "chapter": "pointer",
    "slug": "p25-merge-sorted",
    "order": 25,
    "title": "双指针合并有序数组",
    "difficulty": 4,
    "tags": ["指针", "双指针", "归并"],
    "summary": "用两个指针分别扫描两个有序数组，线性时间完成合并。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n, m <= 20000`",
        "两个数组都按非递减顺序给出",
        "`-10^9 <= a[i] <= 10^9`",
        "合并结果长度为 n + m",
    ],
    "out_of_scope": [
        "两个数组都不会为空",
        "不需要去重，重复元素按原样保留",
        "不要求原地合并，可以申请新数组",
    ],
    "hints": [
        "`int *i = a, *j = b, *k = result;`",
        "比较 `*i` 和 `*j`，把小的放进结果并移动对应指针",
        "某个数组先走完时，把另一个数组剩下的元素依次复制过去",
    ],
    "scales": ["样例（3 + 3）", "单元素与全部相同", "随机 20 + 30", "10000 + 10000",
               "20000 + 20000"],
    "samples": [
        {"input": "3 3\n1 3 5\n2 4 6\n", "output": "1 2 3 4 5 6\n"},
    ],
    "statement": r"""
## 题目描述

读入两个非递减有序数组，把它们合并成一个仍然有序的数组并输出。

要求用两个指针分别扫描两个数组，时间复杂度 $O(n + m)$。

## 输入格式

第一行两个整数 $n$、$m$。

第二行 $n$ 个整数。

第三行 $m$ 个整数。

## 输出格式

一行 $n + m$ 个整数，按非递减顺序排列。

## 说明

不要用「先拼接再排序」的做法，那样是 $O((n+m)\log(n+m))$。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    static int a[20005], b[20005];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    for (int i = 0; i < m; i++) scanf("%d", &b[i]);

    int *result = malloc(sizeof(int) * (size_t)(n + m));
    if (result == NULL) return 0;
    int *i = a, *j = b, *k = result;
    int *i_end = a + n, *j_end = b + m;
    while (i < i_end && j < j_end) {
        if (*i <= *j) {
            *k++ = *i++;
        } else {
            *k++ = *j++;
        }
    }
    while (i < i_end) *k++ = *i++;
    while (j < j_end) *k++ = *j++;

    for (int t = 0; t < n + m; t++) {
        printf("%d%c", result[t], t + 1 == n + m ? '\n' : ' ');
    }
    free(result);
    return 0;
}
""",
    "gen": r"""
import random


def block(a, b):
    return "%d %d\n%s\n%s\n" % (len(a), len(b), " ".join(map(str, a)), " ".join(map(str, b)))


def generate():
    rng = random.Random(225)
    cases = []
    cases.append(("样例", "3 3\n1 3 5\n2 4 6\n"))
    cases.append(("n=1 m=1", "1 1\n5\n2\n"))
    cases.append(("全部相同", block([7] * 10, [7] * 10)))
    cases.append(("一个数组全小于另一个", block([1, 2, 3], [100, 200, 300])))
    for _ in range(3):
        cases.append(("随机小数据", block(sorted(rng.randint(-100, 100) for _ in range(rng.randint(5, 30))),
                                        sorted(rng.randint(-100, 100) for _ in range(rng.randint(5, 30))))))
    cases.append(("10000 + 10000", block(sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)),
                                         sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)))))
    cases.append(("20000 + 20000", block(sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)),
                                         sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)))))
    cases.append(("交替大小", block(list(range(0, 20000, 2)), list(range(1, 20000, 2)))))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n, m = map(int, lines[0].split())
    a = list(map(int, lines[1].split()))[:n]
    b = list(map(int, lines[2].split()))[:m]
    merged = sorted(a + b)
    return " ".join(map(str, merged)) + "\n"
""",
}

PROBLEMS = [P21, P22, P23, P24, P25]

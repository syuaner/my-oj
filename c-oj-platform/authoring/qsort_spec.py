"""qsort 专题两题（a21–a22）。"""

A21 = {
    "chapter": "acm",
    "slug": "a21-merge-intervals",
    "order": 21,
    "title": "区间合并",
    "difficulty": 3,
    "tags": ["qsort", "排序", "结构体", "贪心"],
    "summary": "用 qsort 按左端点排序，再线性扫描合并所有重叠或相接的区间。",
    "time_limit_ms": 1500,
    "constraints": [
        "第一行是数据组数 `T`（`1 <= T <= 10`）",
        "每组先给 `n`（`1 <= n <= 100000`），随后 `n` 行，每行 `l r`",
        "`0 <= l <= r <= 10^9`",
        "重叠或首尾相接的区间需要合并（例如 `[1,2]` 与 `[2,3]` 合并为 `[1,3]`）",
        "输出 `Case k: 合并后区间数 总长度`，总长度用 `long long`",
    ],
    "out_of_scope": [
        "区间保证 l <= r，不需要交换端点",
        "单点区间 `[x,x]` 长度为 0",
        "不需要输出合并后的每个区间",
    ],
    "hints": [
        "定义 `typedef struct { long long l, r; } Interval;`",
        "qsort 的比较函数先比 `l`，`l` 相同再比 `r`",
        "排序后维护当前合并区间的 `[cur_l, cur_r]`：若下一个区间的 `l <= cur_r` 就合并，否则结算并换新区间",
        "总长度是每个合并区间 `cur_r - cur_l` 之和",
    ],
    "scales": ["样例（2 组）", "n = 1 与首尾相接", "包含与嵌套", "随机 T = 3、n = 20",
               "T = 2、n = 100000，以及边界坐标"],
    "samples": [
        {"input": "2\n3\n1 3\n2 5\n7 8\n2\n1 2\n3 4\n",
         "output": "Case 1: 2 5\nCase 2: 2 2\n"},
    ],
    "statement": r"""
## 题目描述

给定 $n$ 个闭区间 $[l_i, r_i]$，合并所有重叠或首尾相接的区间，输出合并后的区间个数与总长度。

## 输入格式

第一行一个整数 $T$，表示数据组数。

每组先给出整数 $n$，随后 $n$ 行，每行两个整数 $l$、$r$。

## 输出格式

每组输出一行：`Case k: 合并后区间数 总长度`。

## 说明

长度指合并后各区间长度之和，例如 $[1,5]$ 的长度为 4。

要求使用 `qsort` 按左端点排序后再线性扫描；不要用 $O(n^2)$ 的两两比较。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long l, r;
} Interval;

static int cmp(const void *pa, const void *pb) {
    const Interval *a = (const Interval *)pa;
    const Interval *b = (const Interval *)pb;
    if (a->l != b->l) return (a->l < b->l) ? -1 : 1;
    if (a->r != b->r) return (a->r < b->r) ? -1 : 1;
    return 0;
}

int main(void) {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    for (int tc = 1; tc <= T; tc++) {
        int n;
        if (scanf("%d", &n) != 1) return 0;
        Interval *a = malloc(sizeof(Interval) * (size_t)n);
        if (a == NULL) return 0;
        for (int i = 0; i < n; i++) {
            scanf("%lld %lld", &a[i].l, &a[i].r);
        }
        qsort(a, (size_t)n, sizeof(Interval), cmp);

        long long count = 0, total = 0;
        long long cur_l = a[0].l, cur_r = a[0].r;
        for (int i = 1; i < n; i++) {
            if (a[i].l <= cur_r) {
                if (a[i].r > cur_r) cur_r = a[i].r;
            } else {
                count++;
                total += cur_r - cur_l;
                cur_l = a[i].l;
                cur_r = a[i].r;
            }
        }
        count++;
        total += cur_r - cur_l;
        printf("Case %d: %lld %lld\n", tc, count, total);
        free(a);
    }
    return 0;
}
""",
    "gen": r"""
import random


def case(rng, n, limit=10 ** 9):
    parts = [str(n)]
    for _ in range(n):
        l = rng.randint(0, limit)
        r = min(limit, l + rng.randint(0, 1000))
        parts.append("%d %d" % (l, r))
    return "\n".join(parts) + "\n"


def fixed(items):
    return "%d\n" % len(items) + "".join("%d %d\n" % (l, r) for l, r in items)


def generate():
    rng = random.Random(421)
    cases = []
    cases.append(("样例", "2\n3\n1 3\n2 5\n7 8\n2\n1 2\n3 4\n"))
    cases.append(("n = 1", "1\n1\n5 5\n"))
    cases.append(("首尾相接", "1\n" + fixed([(1, 2), (2, 3), (3, 4)])))
    cases.append(("包含与嵌套", "1\n" + fixed([(1, 10), (2, 3), (4, 5)])))
    parts = ["3\n"]
    for _ in range(3):
        parts.append(case(rng, 20, 100))
    cases.append(("随机 3 组", "".join(parts)))
    parts = ["2\n"]
    for _ in range(2):
        parts.append(case(rng, 50, 100))
    cases.append(("随机 2 组小数据", "".join(parts)))
    parts = ["3\n"]
    for _ in range(3):
        parts.append(case(rng, 1000, 10000))
    cases.append(("3 组 × n = 1000", "".join(parts)))
    parts = ["2\n"]
    for _ in range(2):
        parts.append(case(rng, 100000))
    cases.append(("2 组 × n = 100000", "".join(parts)))
    cases.append(("全部相同", "1\n" + fixed([(5, 5)] * 100)))
    cases.append(("边界坐标", "1\n" + fixed([(0, 1000000000), (1000000000, 1000000000),
                                              (0, 0), (1, 1)])))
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
        intervals = []
        for _ in range(n):
            l, r = int(tokens[pos]), int(tokens[pos + 1]); pos += 2
            intervals.append((l, r))
        intervals.sort()
        count = total = 0
        cur_l, cur_r = intervals[0]
        for l, r in intervals[1:]:
            if l <= cur_r:
                cur_r = max(cur_r, r)
            else:
                count += 1
                total += cur_r - cur_l
                cur_l, cur_r = l, r
        count += 1
        total += cur_r - cur_l
        out.append("Case %d: %d %d" % (tc, count, total))
    return "\n".join(out) + "\n"
""",
}

A22 = {
    "chapter": "acm",
    "slug": "a22-frequency-sort",
    "order": 22,
    "title": "按出现次数排序",
    "difficulty": 4,
    "tags": ["qsort", "排序", "计数", "结构体"],
    "summary": "先统计每个数的出现次数，再用 qsort 按次数降序、数值升序排序。",
    "time_limit_ms": 1500,
    "constraints": [
        "第一行是数据组数 `T`（`1 <= T <= 10`）",
        "每组先给 `n`（`1 <= n <= 100000`），随后 `n` 个整数",
        "`-10^9 <= a[i] <= 10^9`",
        "按出现次数从多到少输出每个不同的数；次数相同时按数值从小到大",
        "每个不同的数只输出一次",
    ],
    "out_of_scope": [
        "不需要输出出现次数",
        "不需要保留原数组中的重复位置",
        "数据保证至少有一个数",
    ],
    "hints": [
        "先用 qsort 把原数组排序，相同数字就会相邻，便于统计次数",
        "把每个不同数字与它的次数打包成 `typedef struct { long long val; int cnt; } Item;`",
        "再对 `Item` 数组 qsort：先比 `cnt` 降序，`cnt` 相同比 `val` 升序",
    ],
    "scales": ["样例（1 组）", "n = 1 与全部相同", "全部不同与负数", "T = 5、n = 20",
               "n = 100000 与并列次数"],
    "samples": [
        {"input": "1\n6\n3 1 3 2 1 3\n", "output": "3 1 2\n"},
    ],
    "statement": r"""
## 题目描述

给定 $n$ 个整数，统计每个不同整数的出现次数，并按以下规则输出这些不同的数：

1. 出现次数多的排在前面；
2. 出现次数相同时，数值小的排在前面；
3. 每个不同的数只输出一次。

## 输入格式

第一行一个整数 $T$，表示数据组数。

每组先给出整数 $n$，随后给出 $n$ 个整数。

## 输出格式

每组输出一行，为排序后的不同整数，用空格分隔。

## 说明

要求使用 `qsort`。比较函数需要处理「次数」和「数值」两个关键字；次数相同的按数值升序。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long val;
    int cnt;
} Item;

static int cmp_long(const void *pa, const void *pb) {
    long long a = *(const long long *)pa;
    long long b = *(const long long *)pb;
    return (a > b) - (a < b);
}

static int cmp_item(const void *pa, const void *pb) {
    const Item *a = (const Item *)pa;
    const Item *b = (const Item *)pb;
    if (a->cnt != b->cnt) return b->cnt - a->cnt;
    return (a->val > b->val) - (a->val < b->val);
}

int main(void) {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    while (T--) {
        int n;
        if (scanf("%d", &n) != 1) return 0;
        long long *a = malloc(sizeof(long long) * (size_t)n);
        Item *items = malloc(sizeof(Item) * (size_t)n);
        if (a == NULL || items == NULL) return 0;
        for (int i = 0; i < n; i++) scanf("%lld", &a[i]);
        qsort(a, (size_t)n, sizeof(long long), cmp_long);

        int m = 0;
        for (int i = 0; i < n; i++) {
            if (i == 0 || a[i] != a[i - 1]) {
                items[m].val = a[i];
                items[m].cnt = 1;
                m++;
            } else {
                items[m - 1].cnt++;
            }
        }
        qsort(items, (size_t)m, sizeof(Item), cmp_item);
        for (int i = 0; i < m; i++) {
            printf("%lld%c", items[i].val, i + 1 == m ? '\n' : ' ');
        }
        free(a);
        free(items);
    }
    return 0;
}
""",
    "gen": r"""
import random


def case(rng, n, lo, hi):
    vals = [rng.randint(lo, hi) for _ in range(n)]
    return "%d\n%s\n" % (n, " ".join(map(str, vals)))


def generate():
    rng = random.Random(422)
    cases = []
    cases.append(("样例", "1\n6\n3 1 3 2 1 3\n"))
    cases.append(("n = 1", "1\n1\n-7\n"))
    cases.append(("全部相同", "1\n10\n" + " ".join(["5"] * 10) + "\n"))
    cases.append(("全部不同", "1\n8\n8 7 6 5 4 3 2 1\n"))
    cases.append(("含负数", "1\n10\n-1 -1 0 2 2 2 -5 -5 7 0\n"))
    parts = ["5\n"]
    for _ in range(5):
        parts.append(case(rng, 20, 0, 5))
    cases.append(("T = 5、n = 20", "".join(parts)))
    parts = ["3\n"]
    for _ in range(3):
        parts.append(case(rng, 1000, -1000, 1000))
    cases.append(("3 组 × n = 1000", "".join(parts)))
    cases.append(("n = 100000", "1\n" + case(rng, 100000, 1, 100000)))
    cases.append(("n = 60000（跨度大）", "1\n" + case(rng, 60000, -1000000000, 1000000000)))
    cases.append(("并列次数", "1\n12\n1 2 3 1 2 3 4 5 4 5 6 7\n"))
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
        counts = {}
        for _ in range(n):
            v = int(tokens[pos]); pos += 1
            counts[v] = counts.get(v, 0) + 1
        ordered = sorted(counts, key=lambda v: (-counts[v], v))
        out.append(" ".join(map(str, ordered)))
    return "\n".join(out) + "\n"
""",
}

PROBLEMS = [A21, A22]

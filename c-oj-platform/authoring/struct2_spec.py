"""结构体章节（6-10）。"""

# ---------------------------------------------------------------- S06
S06 = {
    "chapter": "struct",
    "slug": "s06-multi-key-sort",
    "order": 6,
    "title": "三关键字排序",
    "difficulty": 3,
    "tags": ["结构体", "排序", "多关键字", "qsort"],
    "summary": "按班级升序、分数降序、姓名升序三重规则排序，练习比较函数的写法。",
    "time_limit_ms": 1500,
    "constraints": [
        "`1 <= n <= 20000`",
        "姓名只含小写英文字母，长度不超过 10，且互不相同",
        "`1 <= class <= 20`",
        "`0 <= score <= 750`",
    ],
    "out_of_scope": [
        "姓名互不相同，因此排序结果唯一",
        "不需要输出班级分组标题，逐行输出即可",
        "输入格式保证正确",
    ],
    "hints": [
        "比较函数中按优先级依次判断：先比班级，再比分数，最后比姓名",
        "班级升序：`a->cls - b->cls`；分数降序：`b->score - a->score`",
        "注意分数差最大 750，不会溢出 int；但写 `b->score - a->score` 时要确认方向",
    ],
    "scales": ["样例（n = 4）", "n = 1 与完全相同的三元组（姓名不同）", "n ≤ 50 的随机数据",
               "n = 5000 与 20000 的随机数据", "n = 20000 的同班同分数据"],
    "samples": [
        {"input": "4\namy 2 600\nbob 1 500\ncarl 2 600\ndave 1 500\n",
         "output": "1 bob 500\n1 dave 500\n2 amy 600\n2 carl 600\n"},
    ],
    "statement": r"""
## 题目描述

学校要给所有学生排一个总榜，规则依次是：

1. 班级编号小的排在前面；
2. 同班中总分高的排在前面；
3. 同班且同分时，姓名按字典序小的排在前面。

给出 $n$ 名学生的姓名、班级和总分，请按上述规则输出排序结果。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行一个姓名、一个班级编号和一个总分。

## 输出格式

共 $n$ 行，每行依次输出班级、姓名、总分，中间用一个空格分隔。

## 说明

推荐使用 `qsort`，在一个比较函数里依次处理三个关键字。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[12];
    int cls;
    int score;
} Student;

int cmp(const void *pa, const void *pb) {
    const Student *a = (const Student *)pa;
    const Student *b = (const Student *)pb;
    if (a->cls != b->cls) return a->cls - b->cls;
    if (a->score != b->score) return b->score - a->score;
    return strcmp(a->name, b->name);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Student *arr = malloc(sizeof(Student) * (size_t)n);
    if (arr == NULL) return 0;
    for (int i = 0; i < n; i++) {
        if (scanf("%11s %d %d", arr[i].name, &arr[i].cls, &arr[i].score) != 3) {
            free(arr);
            return 0;
        }
    }
    qsort(arr, (size_t)n, sizeof(Student), cmp);
    for (int i = 0; i < n; i++) {
        printf("%d %s %d\n", arr[i].cls, arr[i].name, arr[i].score);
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


def block(rng, n, cls_max=20, score_max=750):
    used = set()
    lines = [str(n)]
    for _ in range(n):
        lines.append("%s %d %d" % (rand_name(rng, used), rng.randint(1, cls_max),
                                   rng.randint(0, score_max)))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(106)
    cases = []
    cases.append(("样例", "4\namy 2 600\nbob 1 500\ncarl 2 600\ndave 1 500\n"))
    cases.append(("n=1", "1\nsolo 3 0\n"))
    cases.append(("同班同分只比姓名", block(rng, 6, 1, 500)))
    for _ in range(3):
        cases.append(("小规模随机", block(rng, rng.randint(10, 50))))
    for _ in range(2):
        cases.append(("中等规模随机", block(rng, 5000)))
    cases.append(("n=20000", block(rng, 20000)))
    cases.append(("同班同分的极值", block(rng, 20000, 1, 500)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    rows = []
    for i in range(1, n + 1):
        name, cls, score = lines[i].split()
        rows.append((int(cls), -int(score), name))
    rows.sort()
    return "".join("%d %s %d\n" % (c, name, -s) for c, s, name in rows)
""",
}

# ---------------------------------------------------------------- S07
S07 = {
    "chapter": "struct",
    "slug": "s07-time-add",
    "order": 7,
    "title": "时间加法与进位",
    "difficulty": 3,
    "tags": ["结构体", "函数", "进位"],
    "summary": "给时间结构体加上若干秒，处理秒、分、时乃至跨天的进位。",
    "time_limit_ms": 1000,
    "constraints": [
        "`0 <= h <= 23`，`0 <= m, s <= 59`",
        "`0 <= k <= 10^9`，表示要增加的秒数",
        "所有时间都在同一天内开始计算",
    ],
    "out_of_scope": [
        "不需要处理负的秒数",
        "不需要考虑时区、夏令时",
        "输入保证是合法时间",
    ],
    "hints": [
        "最省事的做法：把时间全部换算成秒，加上 k 后再拆回天、时、分、秒",
        "也可以逐级进位：`s + k` 先处理秒，`/60` 进位到分，再进到小时，最后进到天",
        "输出时分秒时用 `%02lld` 补前导零",
    ],
    "scales": ["样例（跨天）", "k = 0 与恰好跨天", "k 较小（不进位、只进到分）",
               "k 在 10^5 以内的随机数据", "k = 10^9 的最大规模"],
    "samples": [
        {"input": "23 59 59 2\n", "output": "1 00:00:01\n"},
        {"input": "0 0 0 0\n", "output": "0 00:00:00\n"},
    ],
    "statement": r"""
## 题目描述

给出一个时刻（时、分、秒）和要增加的秒数 $k$，请计算加上 $k$ 秒之后的新时刻。

结果可能跨天，因此需要同时输出过去了多少天。

## 输入格式

一行四个整数：$h$、$m$、$s$、$k$。

## 输出格式

一行，格式为 `天数 时:分:秒`，其中时、分、秒都补齐两位，天数是一个非负整数。

例如 `1 00:00:01` 表示 1 天又 0 时 0 分 1 秒。

## 说明

`k` 最大可以达到 $10^9$，请使用 `long long` 保存秒数。
""",
    "solution": r"""
#include <stdio.h>

typedef struct {
    long long days;
    int hour;
    int minute;
    int second;
} Time;

Time add_seconds(Time t, long long k) {
    long long total = t.days * 86400LL + t.hour * 3600LL + t.minute * 60LL + t.second + k;
    Time r;
    r.days = total / 86400LL;
    total %= 86400LL;
    r.hour = (int)(total / 3600);
    total %= 3600;
    r.minute = (int)(total / 60);
    r.second = (int)(total % 60);
    return r;
}

int main(void) {
    int h, m, s;
    long long k;
    if (scanf("%d %d %d %lld", &h, &m, &s, &k) != 4) return 0;
    Time t = {0, h, m, s};
    Time r = add_seconds(t, k);
    printf("%lld %02d:%02d:%02d\n", r.days, r.hour, r.minute, r.second);
    return 0;
}
""",
    "gen": r"""
import random


def line(h, m, s, k):
    return "%d %d %d %d\n" % (h, m, s, k)


def generate():
    rng = random.Random(107)
    cases = []
    cases.append(("样例 1（跨天）", line(23, 59, 59, 2)))
    cases.append(("样例 2（k = 0）", line(0, 0, 0, 0)))
    cases.append(("恰好跨天", line(23, 59, 59, 1)))
    cases.append(("只进到分", line(10, 20, 30, 45)))
    for _ in range(3):
        cases.append(("随机时间", line(rng.randint(0, 23), rng.randint(0, 59),
                                      rng.randint(0, 59), rng.randint(0, 100000))))
    cases.append(("接近一天", line(0, 0, 0, 86399)))
    cases.append(("一天整", line(12, 0, 0, 86400)))
    cases.append(("k = 10^9", line(23, 59, 59, 10 ** 9)))
    return cases
""",
    "brute": r"""
def solve(text):
    h, m, s, k = map(int, text.split())
    total = h * 3600 + m * 60 + s + k
    days, rest = divmod(total, 86400)
    hh, rest = divmod(rest, 3600)
    mm, ss = divmod(rest, 60)
    return "%d %02d:%02d:%02d\n" % (days, hh, mm, ss)
""",
}

# ---------------------------------------------------------------- S08
S08 = {
    "chapter": "struct",
    "slug": "s08-score-patch",
    "order": 8,
    "title": "成绩修改与统计",
    "difficulty": 3,
    "tags": ["结构体", "结构体指针", "更新", "统计"],
    "summary": "用结构体指针查找学生，支持改分与查询，最后统计平均分和第一名。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n, m <= 5000`",
        "学号互不相同，范围是 `1` 到 `10^9`",
        "姓名只含英文字母，长度不超过 19",
        "`0 <= 成绩 <= 100`",
        "操作 `U id x` 与 `Q id` 中的 id 一定存在",
    ],
    "out_of_scope": [
        "不会查询不存在的学号",
        "不需要处理插入或删除学生",
        "平均分保留两位小数，末尾补 0",
    ],
    "hints": [
        "写一个 `Student *find(Student *arr, int n, int id)`，返回指向该学生的指针",
        "拿到指针后直接 `p->score = x` 就能改到原数组，不需要返回新结构体",
        "第一名：分数最高，分数相同取学号最小的；平均分用 `double` 累加",
    ],
    "scales": ["样例（3 名学生）", "n = m = 1 只查询", "n、m ≤ 20 的随机数据",
               "n = m = 1000 的随机数据", "n = m = 5000，包含大量修改"],
    "samples": [
        {"input": "3\n101 Amy 90\n102 Bob 80\n103 Cid 70\n4\nQ 102\nU 102 95\nQ 101\nU 103 100\n",
         "output": "80\n90\n95.00\nCid\n"},
    ],
    "statement": r"""
## 题目描述

维护一份学生成绩单，支持两种操作：

- `U id x`：把学号为 $id$ 的学生的成绩改为 $x$；
- `Q id`：查询学号为 $id$ 的学生当前的成绩，并输出。

所有操作结束后，再输出：

1. 所有学生的平均分（保留两位小数）；
2. 当前成绩最高的学生姓名。如果有多人并列最高，输出学号最小的那位。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行一个学号、姓名和初始成绩。

接下来一行一个整数 $m$。

接下来 $m$ 行，每行是一条操作，格式见题目描述。

## 输出格式

先按顺序输出每次 `Q` 查询到的成绩，每行一个整数。

最后输出两行：平均分（两位小数）和最高分学生的姓名。

## 说明

请把「按学号查找」写成一个返回 `Student *` 的函数，体会结构体指针如何直接修改原数据。
""",
    "solution": r"""
#include <stdio.h>
#include <string.h>

typedef struct {
    int id;
    char name[20];
    int score;
} Student;

Student *find_student(Student *arr, int n, int id) {
    for (int i = 0; i < n; i++) {
        if (arr[i].id == id) return &arr[i];
    }
    return NULL;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static Student stu[5005];
    for (int i = 0; i < n; i++) {
        if (scanf("%d %19s %d", &stu[i].id, stu[i].name, &stu[i].score) != 3) return 0;
    }
    int m;
    if (scanf("%d", &m) != 1) return 0;
    for (int i = 0; i < m; i++) {
        char op[4];
        if (scanf("%3s", op) != 1) return 0;
        if (op[0] == 'U') {
            int id, x;
            if (scanf("%d %d", &id, &x) != 2) return 0;
            Student *p = find_student(stu, n, id);
            if (p != NULL) p->score = x;
        } else {
            int id;
            if (scanf("%d", &id) != 2 - 1) return 0;
            Student *p = find_student(stu, n, id);
            if (p != NULL) printf("%d\n", p->score);
        }
    }
    long long sum = 0;
    Student *best = &stu[0];
    for (int i = 0; i < n; i++) {
        sum += stu[i].score;
        if (stu[i].score > best->score ||
            (stu[i].score == best->score && stu[i].id < best->id)) {
            best = &stu[i];
        }
    }
    printf("%.2f\n", (double)sum / (double)n);
    printf("%s\n", best->name);
    return 0;
}
""",
    "gen": r"""
import random
import string


def generate():
    rng = random.Random(108)
    cases = []

    def build(n, m, update_ratio=0.5):
        ids = rng.sample(range(1, 10 ** 9), n)
        records = []
        lines = [str(n)]
        for sid in ids:
            name = "".join(rng.choice(string.ascii_letters) for _ in range(rng.randint(3, 10)))
            score = rng.randint(0, 100)
            lines.append("%d %s %d" % (sid, name, score))
            records.append([sid, score])
        lines.append(str(m))
        for _ in range(m):
            if rng.random() < update_ratio:
                idx = rng.randrange(n)
                x = rng.randint(0, 100)
                lines.append("U %d %d" % (records[idx][0], x))
                records[idx][1] = x
            else:
                lines.append("Q %d" % rng.choice(ids))
        return "\n".join(lines) + "\n"

    cases.append(("样例", "3\n101 Amy 90\n102 Bob 80\n103 Cid 70\n4\nQ 102\nU 102 95\nQ 101\nU 103 100\n"))
    cases.append(("n=m=1 只查询", build(1, 1, 0.0)))
    cases.append(("只修改不查询", build(5, 5, 1.0)))
    for _ in range(3):
        cases.append(("小规模随机", build(rng.randint(3, 20), rng.randint(5, 20))))
    for _ in range(2):
        cases.append(("中等规模随机", build(1000, 1000)))
    cases.append(("最大规模 / 大量修改", build(5000, 5000, 0.8)))
    cases.append(("同分取小学号", "3\n9 Alice 80\n3 Bob 80\n5 Cid 70\n1\nQ 9\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    students = []
    for i in range(1, n + 1):
        sid, name, score = lines[i].split()
        students.append([int(sid), name, int(score)])
    m = int(lines[n + 1])
    out = []
    idx_by_id = {s[0]: k for k, s in enumerate(students)}
    for i in range(m):
        parts = lines[n + 2 + i].split()
        if parts[0] == "U":
            students[idx_by_id[int(parts[1])]][2] = int(parts[2])
        else:
            out.append(str(students[idx_by_id[int(parts[1])]][2]))
    total = sum(s[2] for s in students)
    out.append("%.2f" % (total / n))
    best = min(students, key=lambda s: (-s[2], s[0]))
    out.append(best[1])
    return "\n".join(out) + "\n"
""",
}

# ---------------------------------------------------------------- S09
S09 = {
    "chapter": "struct",
    "slug": "s09-order-settle",
    "order": 9,
    "title": "订单结算（嵌套结构体）",
    "difficulty": 4,
    "tags": ["结构体", "嵌套结构体", "排序", "模拟"],
    "summary": "订单里含商品数组，先算总额再按阶梯优惠结算，最后排序输出。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 1000`，订单编号互不相同",
        "每单商品数 `1 <= m <= 50`",
        "`1 <= 单价 <= 1000`，`1 <= 数量 <= 100`",
        "商品名只含小写字母，长度不超过 19",
        "订单总额不会超过 int 范围",
    ],
    "out_of_scope": [
        "优惠规则只有三档，不需要处理叠加或四舍五入",
        "输入保证每个订单至少一件商品",
        "不需要输出商品明细，只输出订单编号与应付金额",
    ],
    "hints": [
        "嵌套结构体：`typedef struct { char name[20]; int price, qty; } Item;`，订单里放 `Item items[50]`",
        "先累加 `price * qty` 得到总额，再按规则算减免：满 500 减 50，满 200 减 20",
        "排序规则：应付金额降序，金额相同按订单编号升序",
    ],
    "scales": ["样例（2 个订单）", "n = 1 且未达到优惠门槛", "恰好 200 元与恰好 500 元",
               "n ≤ 200 的随机订单", "n = 1000、每单 50 件商品的最大规模"],
    "samples": [
        {"input": "2\n1 2\napple 100 3\npen 20 2\n2 1\nbook 600 1\n",
         "output": "2 550\n1 320\n"},
    ],
    "statement": r"""
## 题目描述

商店有 $n$ 个订单，每个订单包含若干件商品。请计算每个订单的应付金额，并按应付金额从高到低输出订单编号与金额。

优惠规则如下（只看订单总额，不叠加）：

- 总额满 500 元，减免 50 元；
- 总额满 200 元但不足 500 元，减免 20 元；
- 总额不足 200 元，不减免。

## 输入格式

第一行一个整数 $n$。

接下来依次描述每个订单：

- 一行两个整数：订单编号 $id$ 和商品件数 $m$；
- 接下来 $m$ 行，每行一个商品名、单价和数量。

## 输出格式

共 $n$ 行，每行两个整数：订单编号和应付金额。按应付金额从高到低排序；金额相同时订单编号小的在前。

## 说明

请用嵌套结构体表示订单与商品，例如订单结构体里包含一个商品结构体数组。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[20];
    int price;
    int qty;
} Item;

typedef struct {
    int id;
    Item items[50];
    int count;
    int payable;
} Order;

int cmp(const void *pa, const void *pb) {
    const Order *a = (const Order *)pa;
    const Order *b = (const Order *)pb;
    if (a->payable != b->payable) return b->payable - a->payable;
    return a->id - b->id;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static Order orders[1005];
    for (int i = 0; i < n; i++) {
        if (scanf("%d %d", &orders[i].id, &orders[i].count) != 2) return 0;
        int total = 0;
        for (int j = 0; j < orders[i].count; j++) {
            if (scanf("%19s %d %d", orders[i].items[j].name,
                      &orders[i].items[j].price, &orders[i].items[j].qty) != 3) return 0;
            total += orders[i].items[j].price * orders[i].items[j].qty;
        }
        int cut = 0;
        if (total >= 500) cut = 50;
        else if (total >= 200) cut = 20;
        orders[i].payable = total - cut;
    }
    qsort(orders, (size_t)n, sizeof(Order), cmp);
    for (int i = 0; i < n; i++) {
        printf("%d %d\n", orders[i].id, orders[i].payable);
    }
    return 0;
}
""",
    "gen": r"""
import random


def order_lines(rng, oid, m, max_price=1000):
    total = 0
    lines = ["%d %d" % (oid, m)]
    for _ in range(m):
        price = rng.randint(1, max_price)
        qty = rng.randint(1, 100)
        name = "".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(rng.randint(3, 10)))
        lines.append("%s %d %d" % (name, price, qty))
    return lines


def build(rng, n, min_items=1, max_items=8):
    lines = [str(n)]
    for oid in range(1, n + 1):
        m = rng.randint(min_items, max_items)
        lines.extend(order_lines(rng, oid, m))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(109)
    cases = []
    cases.append(("样例", "2\n1 2\napple 100 3\npen 20 2\n2 1\nbook 600 1\n"))
    cases.append(("小额订单", "1\n1 1\npen 10 1\n"))
    cases.append(("恰好 200 与恰好 500", "2\n1 2\na 100 1\nb 100 1\n2 1\nc 500 1\n"))
    for _ in range(3):
        cases.append(("随机订单", build(rng, rng.randint(3, 20), 1, 4)))
    for _ in range(2):
        cases.append(("中等规模", build(rng, 200, 1, 8)))
    cases.append(("最大规模 / 每单 50 件", build(rng, 1000, 50, 50)))
    cases.append(("金额并列", "3\n8 1\na 300 1\n2 1\nb 300 1\n5 1\nc 100 3\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    tokens = text.split()
    pos = 0
    n = int(tokens[pos]); pos += 1
    orders = []
    for _ in range(n):
        oid = int(tokens[pos]); m = int(tokens[pos + 1]); pos += 2
        total = 0
        for _ in range(m):
            pos += 1  # name
            price = int(tokens[pos]); qty = int(tokens[pos + 1]); pos += 2
            total += price * qty
        if total >= 500:
            cut = 50
        elif total >= 200:
            cut = 20
        else:
            cut = 0
        orders.append((total - cut, oid))
    orders.sort(key=lambda x: (-x[0], x[1]))
    return "".join("%d %d\n" % (oid, pay) for pay, oid in orders)
""",
}

# ---------------------------------------------------------------- S10
S10 = {
    "chapter": "struct",
    "slug": "s10-rect-union-area",
    "order": 10,
    "title": "矩形面积并",
    "difficulty": 4,
    "tags": ["结构体", "几何", "排序", "去重"],
    "summary": "多个轴对齐矩形可能有重叠，求它们并集的面积，练习结构体与坐标压缩。",
    "time_limit_ms": 2000,
    "constraints": [
        "`1 <= n <= 100`",
        "`0 <= x1 < x2 <= 10000`，`0 <= y1 < y2 <= 10000`",
        "所有坐标都是整数",
        "答案不超过 `10^8`，可以用 int 保存",
    ],
    "out_of_scope": [
        "矩形都是轴对齐的，不需要处理旋转或斜边",
        "不会出现退化矩形（宽或高为 0）",
        "只需要输出面积，不需要输出覆盖区域",
    ],
    "hints": [
        "把矩形定义成 `typedef struct { int x1, y1, x2, y2; } Rect;`",
        "收集所有横坐标和纵坐标，排序去重，得到不超过 200 条网格线",
        "枚举压缩后的小格子，只要它被任意矩形覆盖，就累加 `(dx * dy)`；n 很小，这种 O(n^3) 做法足够快",
    ],
    "scales": ["样例（2 个重叠矩形）", "单个矩形与完全相同的两个矩形", "互不相交的矩形",
               "随机 20 个矩形", "100 个矩形（大量重叠）"],
    "samples": [
        {"input": "2\n0 0 2 2\n1 1 3 3\n", "output": "7\n"},
    ],
    "statement": r"""
## 题目描述

给定 $n$ 个边与坐标轴平行的矩形，求它们覆盖的总面积（重叠部分只算一次）。

## 输入格式

第一行一个整数 $n$。

接下来 $n$ 行，每行四个整数 $x_1$、$y_1$、$x_2$、$y_2$，表示左下角和右上角坐标。

## 输出格式

一行一个整数，表示并集面积。

## 说明

坐标范围不大（$0 \le x, y \le 10000$），但 $10000 \times 10000$ 的网格太大，建议先把出现的横、纵坐标排序去重，再在压缩后的网格上统计。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int x1, y1, x2, y2;
} Rect;

int cmp_int(const void *pa, const void *pb) {
    int a = *(const int *)pa;
    int b = *(const int *)pb;
    return (a > b) - (a < b);
}

int unique_sorted(int *arr, int n) {
    qsort(arr, (size_t)n, sizeof(int), cmp_int);
    int k = 0;
    for (int i = 0; i < n; i++) {
        if (k == 0 || arr[i] != arr[k - 1]) arr[k++] = arr[i];
    }
    return k;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static Rect rects[105];
    static int xs[210], ys[210];
    for (int i = 0; i < n; i++) {
        if (scanf("%d %d %d %d", &rects[i].x1, &rects[i].y1,
                  &rects[i].x2, &rects[i].y2) != 4) return 0;
        xs[2 * i] = rects[i].x1;
        xs[2 * i + 1] = rects[i].x2;
        ys[2 * i] = rects[i].y1;
        ys[2 * i + 1] = rects[i].y2;
    }
    int nx = unique_sorted(xs, 2 * n);
    int ny = unique_sorted(ys, 2 * n);
    long long area = 0;
    for (int i = 0; i + 1 < nx; i++) {
        for (int j = 0; j + 1 < ny; j++) {
            int cx = xs[i], cy = ys[j];
            for (int k = 0; k < n; k++) {
                if (rects[k].x1 <= cx && cx < rects[k].x2 &&
                    rects[k].y1 <= cy && cy < rects[k].y2) {
                    area += (long long)(xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j]);
                    break;
                }
            }
        }
    }
    printf("%lld\n", area);
    return 0;
}
""",
    "gen": r"""
import random


def build(rng, rects):
    lines = [str(len(rects))]
    for x1, y1, x2, y2 in rects:
        lines.append("%d %d %d %d" % (x1, y1, x2, y2))
    return "\n".join(lines) + "\n"


def random_rects(rng, n, limit=10000, max_size=2000):
    out = []
    for _ in range(n):
        x1 = rng.randint(0, limit - 1)
        y1 = rng.randint(0, limit - 1)
        x2 = min(limit, x1 + rng.randint(1, max_size))
        y2 = min(limit, y1 + rng.randint(1, max_size))
        if x2 == x1 or y2 == y1:
            x2, y2 = x1 + 1, y1 + 1
        out.append((x1, y1, x2, y2))
    return out


def generate():
    rng = random.Random(110)
    cases = []
    cases.append(("样例", "2\n0 0 2 2\n1 1 3 3\n"))
    cases.append(("单个矩形", "1\n5 5 9 12\n"))
    cases.append(("完全相同的两个矩形", "2\n0 0 4 4\n0 0 4 4\n"))
    cases.append(("互不相交", "3\n0 0 1 1\n10 10 11 11\n20 0 21 5\n"))
    cases.append(("一个包含另一个", "2\n0 0 100 100\n10 10 20 20\n"))
    for _ in range(2):
        cases.append(("随机小数据", build(rng, random_rects(rng, rng.randint(3, 10), 50, 20))))
    cases.append(("随机 20 个", build(rng, random_rects(rng, 20))))
    cases.append(("100 个大量重叠", build(rng, random_rects(rng, 100, 1000, 300))))
    cases.append(("100 个铺满边界", build(rng, random_rects(rng, 100, 10000, 5000))))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n = int(lines[0])
    rects = []
    xs, ys = set(), set()
    for i in range(1, n + 1):
        x1, y1, x2, y2 = map(int, lines[i].split())
        rects.append((x1, y1, x2, y2))
        xs.update((x1, x2))
        ys.update((y1, y2))
    xs, ys = sorted(xs), sorted(ys)
    area = 0
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cx, cy = xs[i], ys[j]
            if any(x1 <= cx < x2 and y1 <= cy < y2 for x1, y1, x2, y2 in rects):
                area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
    return "%d\n" % area
""",
}

PROBLEMS = [S06, S07, S08, S09, S10]

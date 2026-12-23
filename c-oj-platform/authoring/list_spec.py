"""链表章节（1-10）。"""

L01 = {
    "chapter": "list",
    "slug": "l01-array-linked-list",
    "order": 1,
    "title": "排队顺序（数组模拟链表）",
    "difficulty": 2,
    "tags": ["链表", "数组模拟", "遍历"],
    "summary": "每个人只记得自己后面是谁，从队首一路走下去，输出整条队伍。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 20000`",
        "队首编号 `h` 在 `1` 到 `n` 之间",
        "`next[i]` 表示排在 i 后面的人，`0` 表示没有人",
        "保证从 h 出发能恰好访问每个编号一次",
    ],
    "out_of_scope": [
        "不需要处理环",
        "不需要处理多人同时记得同一个后继的情况",
        "不需要真正 malloc，用 next 数组即可",
    ],
    "hints": [
        "`int next[20005];`，读入时直接存后继",
        "从 `cur = h` 开始，`while (cur != 0) { 输出 cur; cur = next[cur]; }`",
        "这类「数组模拟链表」在竞赛中比指针版更快，也不容易出错",
    ],
    "scales": ["样例（5 人）", "n = 1 与两人队伍", "随机 20 人", "随机 10000 人",
               "随机 20000 人"],
    "samples": [
        {"input": "5 3\n1 0\n2 4\n3 2\n4 5\n5 1\n",
         "output": "3 2 4 5 1\n"},
    ],
    "statement": r"""
## 题目描述

$n$ 个人排队，每个人只记得自己后面是谁。给出队首编号和每个人的后继，请从队首开始依次输出整个队伍。

## 输入格式

第一行两个整数 $n$、$h$，表示人数和队首编号。

接下来 $n$ 行，每行两个整数 $i$、$next_i$，表示编号 $i$ 的人后面是 $next_i$（`0` 表示后面没人）。

## 输出格式

一行，从队首到队尾输出每个人的编号，用空格分隔。

## 说明

请用数组 `next[]` 模拟链表，从队首一路沿着 `next` 走。
""",
    "solution": r"""
#include <stdio.h>

int main(void) {
    int n, head;
    if (scanf("%d %d", &n, &head) != 2) return 0;
    static int next[20005];
    for (int i = 0; i < n; i++) {
        int id, nxt;
        if (scanf("%d %d", &id, &nxt) != 2) return 0;
        next[id] = nxt;
    }
    int cur = head;
    int first = 1;
    while (cur != 0) {
        if (!first) putchar(' ');
        printf("%d", cur);
        first = 0;
        cur = next[cur];
    }
    putchar('\n');
    return 0;
}
""",
    "gen": r"""
import random


def build(perm, head_first=True):
    n = len(perm)
    nxt = {}
    for i in range(n):
        nxt[perm[i]] = perm[i + 1] if i + 1 < n else 0
    lines = ["%d %d" % (n, perm[0])]
    for i in range(1, n + 1):
        lines.append("%d %d" % (i, nxt[i]))
    return "\n".join(lines) + "\n"


def generate():
    rng = random.Random(301)
    cases = []
    cases.append(("样例", "5 3\n1 0\n2 4\n3 2\n4 5\n5 1\n"))
    cases.append(("n=1", "1 1\n1 0\n"))
    cases.append(("两人队伍", "2 2\n1 0\n2 1\n"))
    for _ in range(3):
        perm = list(range(1, rng.randint(10, 30) + 1))
        rng.shuffle(perm)
        cases.append(("随机队列", build(perm)))
    for _ in range(2):
        perm = list(range(1, 10001))
        rng.shuffle(perm)
        cases.append(("10000 人", build(perm)))
    perm = list(range(1, 20001))
    rng.shuffle(perm)
    cases.append(("20000 人", build(perm)))
    perm = list(range(1, 20001))
    cases.append(("20000 人顺序队列", build(perm)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n, head = map(int, lines[0].split())
    nxt = {}
    for i in range(1, n + 1):
        a, b = map(int, lines[i].split())
        nxt[a] = b
    order = []
    cur = head
    while cur:
        order.append(str(cur))
        cur = nxt[cur]
    return " ".join(order) + "\n"
""",
}

L02 = {
    "chapter": "list",
    "slug": "l02-build-list",
    "order": 2,
    "title": "尾插法建立单链表",
    "difficulty": 2,
    "tags": ["链表", "malloc", "尾插法"],
    "summary": "用 malloc 建结点、用尾指针保持队尾，按输入顺序输出链表。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 20000`",
        "`-10^9 <= a[i] <= 10^9`",
        "要求使用 malloc 动态申请结点，并在程序结束前释放",
    ],
    "out_of_scope": [
        "不需要处理插入和删除",
        "不需要反转链表",
        "输出一行即可，元素之间用空格分隔",
    ],
    "hints": [
        "`typedef struct Node { int val; struct Node *next; } Node;`",
        "维护 `head` 和 `tail`：新结点接到 `tail->next`，再让 `tail` 指向新结点",
        "第一个结点要特殊处理：`head = tail = new_node`",
    ],
    "scales": ["样例（n = 5）", "n = 1 与全相同", "n ≤ 20 的随机数据", "n = 10000 / 20000 的随机数据",
               "n = 200 全负数"],
    "samples": [{"input": "5\n10 20 30 40 50\n", "output": "10 20 30 40 50\n"}],
    "statement": r"""
## 题目描述

读入 $n$ 个整数，用尾插法建立一条单链表（保持输入顺序），然后遍历输出，最后释放所有结点。

## 输入格式

第一行一个整数 $n$。

第二行 $n$ 个整数。

## 输出格式

一行 $n$ 个整数，顺序与输入相同。

## 说明

请务必使用 `malloc` 申请结点，并写一个循环 `free` 掉所有结点。尾插法的关键是维护尾指针 `tail`。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Node *head = NULL, *tail = NULL;
    for (int i = 0; i < n; i++) {
        int x;
        if (scanf("%d", &x) != 1) return 0;
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return 0;
        node->val = x;
        node->next = NULL;
        if (head == NULL) {
            head = tail = node;
        } else {
            tail->next = node;
            tail = node;
        }
    }
    for (Node *p = head; p != NULL; p = p->next) {
        printf("%d%c", p->val, p->next == NULL ? '\n' : ' ');
    }
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(302)
    cases = []
    cases.append(("样例", "5\n10 20 30 40 50\n"))
    cases.append(("n=1", "1\n-7\n"))
    cases.append(("全部相同", block([9] * 20)))
    for _ in range(3):
        cases.append(("小规模随机", block([rng.randint(-1000, 1000) for _ in range(rng.randint(5, 30))])))
    cases.append(("n=10000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)])))
    cases.append(("n=20000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)])))
    cases.append(("n=20000 递增", block(list(range(1, 20001)))))
    cases.append(("n=200 全负数", block([-i for i in range(200, 0, -1)])))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = list(map(int, lines[1].split()))[:n]
    return " ".join(map(str, vals)) + "\n"
""",
}

L03 = {
    "chapter": "list",
    "slug": "l03-insert-delete-query",
    "order": 3,
    "title": "单链表插入、删除与查询",
    "difficulty": 3,
    "tags": ["链表", "插入", "删除", "指针操作"],
    "summary": "在指定结点后插入、按值删除、按位置查询，练熟 next 指针的维护。",
    "time_limit_ms": 1500,
    "constraints": [
        "`1 <= n, q <= 5000`",
        "链表中所有结点的值互不相同，范围是 `1` 到 `10^9`",
        "`I x y` 中的 x 一定存在，且 y 不与任何结点重复",
        "`D x` 和 `Q k` 都保证合法（x 存在，k 不超过当前长度）",
        "一次操作后链表长度至少为 1",
    ],
    "out_of_scope": [
        "不需要判断 x 是否存在",
        "不需要处理删除后链表为空的情况",
        "查询按 1 开始计数",
    ],
    "hints": [
        "插入：找到 `x` 结点 `p`，新结点 `q` 执行 `q->next = p->next; p->next = q;`，顺序不能反",
        "删除：用 `Node **pp = &head; while (*pp && (*pp)->val != x) pp = &(*pp)->next;`，找到后 `*pp = (*pp)->next`",
        "删除尾结点时记得更新 `tail`；插入到尾结点后也要更新 `tail`",
    ],
    "scales": ["样例（4 次操作）", "n = 1 与只查询", "n、q ≤ 30 的随机操作", "n = q = 2000 的随机操作",
               "n = q = 5000 的随机操作"],
    "samples": [
        {"input": "5 4\n10 20 30 40 50\nQ 3\nI 20 25\nD 40\nQ 5\n",
         "output": "30\n50\n10 20 25 30 50\n"},
    ],
    "statement": r"""
## 题目描述

维护一条整数单链表，支持三种操作：

- `I x y`：在值为 $x$ 的结点后面插入一个值为 $y$ 的新结点（若 $x$ 是尾结点，就插在末尾）；
- `D x`：删除值为 $x$ 的结点；
- `Q k`：输出当前链表中第 $k$ 个结点的值（从 1 开始计数）。

## 输入格式

第一行两个整数 $n$、$q$。

第二行 $n$ 个整数，表示初始链表。

接下来 $q$ 行，每行一条操作，格式见题目描述。

## 输出格式

先按顺序输出每次 `Q` 的结果，每行一个整数。

最后一行输出所有操作结束后的链表，元素之间用空格分隔。

## 说明

请使用 `malloc`/`free` 和真实的 `Node *` 指针，不要用数组模拟。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

static Node *head = NULL;
static Node *tail = NULL;
static int size = 0;

Node *find_node(int x) {
    for (Node *p = head; p != NULL; p = p->next) {
        if (p->val == x) return p;
    }
    return NULL;
}

void insert_after(Node *p, int y) {
    Node *q = malloc(sizeof(Node));
    if (q == NULL) return;
    q->val = y;
    q->next = p->next;
    p->next = q;
    if (p == tail) tail = q;
    size++;
}

void delete_value(int x) {
    Node *prev = NULL;
    Node *cur = head;
    while (cur != NULL && cur->val != x) {
        prev = cur;
        cur = cur->next;
    }
    if (cur == NULL) return;
    if (prev == NULL) head = cur->next;
    else prev->next = cur->next;
    if (cur == tail) tail = prev;
    free(cur);
    size--;
}

int query(int k) {
    Node *p = head;
    for (int i = 1; i < k && p != NULL; i++) p = p->next;
    return p != NULL ? p->val : -1;
}

int main(void) {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    for (int i = 0; i < n; i++) {
        int x;
        if (scanf("%d", &x) != 1) return 0;
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return 0;
        node->val = x;
        node->next = NULL;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            tail = node;
        }
        size++;
    }
    for (int i = 0; i < q; i++) {
        char op[4];
        if (scanf("%3s", op) != 1) return 0;
        if (op[0] == 'I') {
            int x, y;
            if (scanf("%d %d", &x, &y) != 2) return 0;
            Node *p = find_node(x);
            if (p != NULL) insert_after(p, y);
        } else if (op[0] == 'D') {
            int x;
            if (scanf("%d", &x) != 1) return 0;
            delete_value(x);
        } else {
            int k;
            if (scanf("%d", &k) != 1) return 0;
            printf("%d\n", query(k));
        }
    }
    int first = 1;
    for (Node *p = head; p != NULL; p = p->next) {
        if (!first) putchar(' ');
        printf("%d", p->val);
        first = 0;
    }
    putchar('\n');
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
""",
    "gen": r"""
import random


def build_case(rng, n, q):
    vals = rng.sample(range(1, 10 ** 9), n)
    current = list(vals)
    op_lines = []
    used = set(vals)
    for _ in range(q):
        r = rng.random()
        if r < 0.4 and len(current) > 0:
            x = rng.choice(current)
            while True:
                y = rng.randint(1, 10 ** 9)
                if y not in used:
                    used.add(y)
                    break
            pos = current.index(x)
            current.insert(pos + 1, y)
            op_lines.append("I %d %d" % (x, y))
        elif r < 0.6 and len(current) > 1:
            x = rng.choice(current)
            current.remove(x)
            op_lines.append("D %d" % x)
        else:
            k = rng.randint(1, len(current))
            op_lines.append("Q %d" % k)
    lines = ["%d %d" % (n, q), " ".join(map(str, current if False else vals))]
    lines.extend(op_lines)
    return "\n".join(lines) + "\n", current, op_lines


def generate():
    rng = random.Random(303)
    cases = []
    cases.append(("样例", "5 4\n10 20 30 40 50\nQ 3\nI 20 25\nD 40\nQ 5\n"))
    cases.append(("n=1 只查询", "1 3\n42\nQ 1\nI 42 7\nQ 2\n"))
    cases.append(("只删除到尾", "3 2\n1 2 3\nD 1\nD 2\n"))
    for _ in range(3):
        n = rng.randint(2, 30)
        q = rng.randint(5, 30)
        text, cur, ops = build_case(rng, n, q)
        cases.append(("小规模随机", text))
    for _ in range(2):
        text, cur, ops = build_case(rng, 2000, 2000)
        cases.append(("n=q=2000", text))
    text, cur, ops = build_case(rng, 5000, 5000)
    cases.append(("n=q=5000", text))
    text, cur, ops = build_case(rng, 5000, 5000)
    cases.append(("n=q=5000 第二次", text))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n, q = map(int, lines[0].split())
    cur = list(map(int, lines[1].split()))[:n]
    answers = []
    for i in range(q):
        parts = lines[2 + i].split()
        if parts[0] == "I":
            x, y = int(parts[1]), int(parts[2])
            cur.insert(cur.index(x) + 1, y)
        elif parts[0] == "D":
            cur.remove(int(parts[1]))
        else:
            answers.append(str(cur[int(parts[1]) - 1]))
    return "\n".join(answers) + "\n" + " ".join(map(str, cur)) + "\n"
""",
}

L04 = {
    "chapter": "list",
    "slug": "l04-reverse-list",
    "order": 4,
    "title": "单链表逆置",
    "difficulty": 3,
    "tags": ["链表", "逆置", "指针操作"],
    "summary": "用三个指针逐个把 next 方向翻转，完成链表逆置。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 20000`",
        "`-10^9 <= a[i] <= 10^9`",
        "要求原地逆置，不能把值复制到数组里再倒着输出",
    ],
    "out_of_scope": [
        "不需要处理空链表",
        "不需要判断环",
        "输出一行，末尾空格不影响判题",
    ],
    "hints": [
        "维护 `prev`、`cur`、`next` 三个指针",
        "每一步：`next = cur->next; cur->next = prev; prev = cur; cur = next;`",
        "循环结束后 `prev` 就是新的头结点",
    ],
    "scales": ["样例（n = 5）", "n = 1 与 n = 2", "n ≤ 20 的随机数据", "n = 10000 / 20000 的随机数据",
               "n = 20000 的递增 / 递减数据"],
    "samples": [{"input": "5\n1 2 3 4 5\n", "output": "5 4 3 2 1\n"}],
    "statement": r"""
## 题目描述

读入 $n$ 个整数建立单链表，把它原地逆置后按新顺序输出。

## 输入格式

第一行一个整数 $n$。

第二行 $n$ 个整数。

## 输出格式

一行 $n$ 个整数，表示逆置后的链表。

## 说明

请只修改 `next` 指针，不要交换结点的值，也不要借助数组。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Node *head = NULL, *tail = NULL;
    for (int i = 0; i < n; i++) {
        int x;
        if (scanf("%d", &x) != 1) return 0;
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return 0;
        node->val = x;
        node->next = NULL;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            tail = node;
        }
    }

    Node *prev = NULL, *cur = head;
    while (cur != NULL) {
        Node *next = cur->next;
        cur->next = prev;
        prev = cur;
        cur = next;
    }
    head = prev;

    for (Node *p = head; p != NULL; p = p->next) {
        printf("%d%c", p->val, p->next == NULL ? '\n' : ' ');
    }
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(304)
    cases = []
    cases.append(("样例", "5\n1 2 3 4 5\n"))
    cases.append(("n=1", "1\n0\n"))
    cases.append(("n=2", "2\n-3 8\n"))
    for _ in range(3):
        cases.append(("小规模随机", block([rng.randint(-1000, 1000) for _ in range(rng.randint(3, 30))])))
    cases.append(("n=10000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)])))
    cases.append(("n=20000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)])))
    cases.append(("n=20000 递增", block(list(range(1, 20001)))))
    cases.append(("n=20000 递减", block(list(range(20000, 0, -1)))))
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

L05 = {
    "chapter": "list",
    "slug": "l05-merge-lists",
    "order": 5,
    "title": "合并两个有序链表",
    "difficulty": 3,
    "tags": ["链表", "归并", "指针操作"],
    "summary": "把两条有序链表按值归并成一条，练指针的接驳。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n, m <= 10000`",
        "两条链表都按非递减顺序给出",
        "`-10^9 <= a[i] <= 10^9`",
        "重复元素全部保留",
    ],
    "out_of_scope": [
        "两条链表都不为空",
        "不需要去重",
        "不需要原地合并，可以新建结点",
    ],
    "hints": [
        "创建两个哨兵结点（dummy）简化边界，最后返回 `dummy.next`",
        "比较两个头结点的值，把小的接到结果尾部并后移",
        "某条链表走完后，把另一条剩余部分直接接到尾部",
    ],
    "scales": ["样例（3 + 3）", "n = m = 1 与全部相同", "随机 20 + 30", "5000 + 5000",
               "10000 + 10000"],
    "samples": [
        {"input": "3 3\n1 3 5\n2 4 6\n", "output": "1 2 3 4 5 6\n"},
    ],
    "statement": r"""
## 题目描述

给定两条按非递减顺序排列的单链表，把它们合并成一条仍然有序的链表并输出。

## 输入格式

第一行两个整数 $n$、$m$。

第二行 $n$ 个整数，表示第一条链表。

第三行 $m$ 个整数，表示第二条链表。

## 输出格式

一行 $n + m$ 个整数，表示合并后的链表。

## 说明

推荐使用「哨兵结点」避免处理空链表的边界。合并后请释放不再需要的结点。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

Node *make_list(int n) {
    Node *head = NULL, *tail = NULL;
    for (int i = 0; i < n; i++) {
        int x;
        if (scanf("%d", &x) != 1) return head;
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return head;
        node->val = x;
        node->next = NULL;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            tail = node;
        }
    }
    return head;
}

Node *merge(Node *a, Node *b) {
    Node dummy;
    dummy.val = 0;
    dummy.next = NULL;
    Node *tail = &dummy;
    while (a != NULL && b != NULL) {
        if (a->val <= b->val) {
            tail->next = a;
            a = a->next;
        } else {
            tail->next = b;
            b = b->next;
        }
        tail = tail->next;
    }
    tail->next = (a != NULL) ? a : b;
    return dummy.next;
}

int main(void) {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    Node *a = make_list(n);
    Node *b = make_list(m);
    Node *head = merge(a, b);
    for (Node *p = head; p != NULL; p = p->next) {
        printf("%d%c", p->val, p->next == NULL ? '\n' : ' ');
    }
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(a, b):
    return "%d %d\n%s\n%s\n" % (len(a), len(b), " ".join(map(str, a)), " ".join(map(str, b)))


def generate():
    rng = random.Random(305)
    cases = []
    cases.append(("样例", "3 3\n1 3 5\n2 4 6\n"))
    cases.append(("n=m=1", "1 1\n5\n2\n"))
    cases.append(("全部相同", block([7] * 8, [7] * 8)))
    cases.append(("交错", block([1, 4, 7, 10], [2, 3, 8, 11])))
    for _ in range(3):
        a = sorted(rng.randint(-100, 100) for _ in range(rng.randint(3, 20)))
        b = sorted(rng.randint(-100, 100) for _ in range(rng.randint(3, 20)))
        cases.append(("随机小数据", block(a, b)))
    cases.append(("5000 + 5000", block(sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(5000)),
                                       sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(5000)))))
    cases.append(("10000 + 10000", block(sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)),
                                          sorted(rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)))))
    cases.append(("交替大小", block(list(range(0, 10000, 2)), list(range(1, 10000, 2)))))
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

L06 = {
    "chapter": "list",
    "slug": "l06-remove-duplicates",
    "order": 6,
    "title": "删除有序链表中的重复元素",
    "difficulty": 3,
    "tags": ["链表", "去重", "指针操作"],
    "summary": "有序链表中重复值相邻，用 next 指针就地跳过重复结点。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 20000`",
        "链表按非递减顺序给出",
        "每个重复值只保留一个",
        "`-10^9 <= a[i] <= 10^9`",
    ],
    "out_of_scope": [
        "链表已经有序，不需要自己排序",
        "不需要处理无序链表去重",
        "不需要保持重复元素之间的其他信息",
    ],
    "hints": [
        "从 `p = head` 开始，比较 `p->val` 和 `p->next->val`",
        "相同就 `q = p->next; p->next = q->next; free(q);`，不要移动 p",
        "不同才 `p = p->next`",
    ],
    "scales": ["样例（7 个结点）", "n = 1 与全部相同", "少量重复", "10000 个结点（大量重复）",
               "20000 个结点（大量重复）"],
    "samples": [{"input": "7\n1 1 2 3 3 3 4\n", "output": "1 2 3 4\n"}],
    "statement": r"""
## 题目描述

给定一条按非递减顺序排列的单链表，删除重复元素，使每个值只出现一次，然后输出链表。

## 输入格式

第一行一个整数 $n$。

第二行 $n$ 个整数，按非递减顺序给出。

## 输出格式

一行，输出删除重复元素后的链表，元素之间用空格分隔。

## 说明

请真正释放被删除的结点，不要只是跳过输出。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Node *head = NULL, *tail = NULL;
    for (int i = 0; i < n; i++) {
        int x;
        if (scanf("%d", &x) != 1) return 0;
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return 0;
        node->val = x;
        node->next = NULL;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            tail = node;
        }
    }

    Node *p = head;
    while (p != NULL && p->next != NULL) {
        if (p->val == p->next->val) {
            Node *dup = p->next;
            p->next = dup->next;
            free(dup);
        } else {
            p = p->next;
        }
    }

    for (Node *q = head; q != NULL; q = q->next) {
        printf("%d%c", q->val, q->next == NULL ? '\n' : ' ');
    }
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(306)
    cases = []
    cases.append(("样例", "7\n1 1 2 3 3 3 4\n"))
    cases.append(("n=1", "1\n5\n"))
    cases.append(("全部相同", block([2] * 30)))
    cases.append(("无重复", block([1, 2, 3, 4, 5])))
    for _ in range(3):
        cases.append(("少量重复", block(sorted(rng.randint(0, 10) for _ in range(rng.randint(5, 30))))))
    cases.append(("10000 个大量重复", block(sorted(rng.randint(0, 50) for _ in range(10000)))))
    cases.append(("20000 个大量重复", block(sorted(rng.randint(0, 100) for _ in range(20000)))))
    cases.append(("20000 个全相同", block([42] * 20000)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = list(map(int, lines[1].split()))[:n]
    out = []
    for v in vals:
        if not out or out[-1] != v:
            out.append(v)
    return " ".join(map(str, out)) + "\n"
""",
}

L07 = {
    "chapter": "list",
    "slug": "l07-middle-node",
    "order": 7,
    "title": "快慢指针找中间结点",
    "difficulty": 3,
    "tags": ["链表", "快慢指针", "双指针"],
    "summary": "快指针每次走两步、慢指针走一步，一次遍历找到中间结点。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 20000`",
        "`-10^9 <= a[i] <= 10^9`",
        "中间结点定义为第 `floor(n/2) + 1` 个结点（从 1 开始）",
        "只允许遍历一次，不能先数长度再走",
    ],
    "out_of_scope": [
        "不需要处理环",
        "不需要输出中间结点的位置",
        "n 为偶数时取偏后的那个中间结点",
    ],
    "hints": [
        "`slow = head; fast = head;`",
        "`while (fast != NULL && fast->next != NULL) { slow = slow->next; fast = fast->next->next; }`",
        "循环结束时 `slow` 恰好是第 ceil(n/2) 个结点；先自己用 n = 4、5 验证一下",
    ],
    "scales": ["样例（n = 5）", "n = 1 与 n = 4（偶数）", "n ≤ 20 的随机数据",
               "n = 10000 的随机数据", "n = 20000 的随机数据"],
    "samples": [{"input": "5\n1 2 3 4 5\n", "output": "3\n"}],
    "statement": r"""
## 题目描述

给定一条单链表，输出中间结点的值。

中间结点定义为第 $\lfloor n/2 \rfloor + 1$ 个结点。例如 $n=4$ 时输出第 3 个结点，$n=5$ 时输出第 3 个结点。

## 输入格式

第一行一个整数 $n$。

第二行 $n$ 个整数。

## 输出格式

一行一个整数，表示中间结点的值。

## 说明

请使用快慢指针，只遍历一次链表。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Node *head = NULL, *tail = NULL;
    for (int i = 0; i < n; i++) {
        int x;
        if (scanf("%d", &x) != 1) return 0;
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return 0;
        node->val = x;
        node->next = NULL;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            tail = node;
        }
    }

    Node *slow = head, *fast = head;
    while (fast != NULL && fast->next != NULL) {
        slow = slow->next;
        fast = fast->next->next;
    }
    printf("%d\n", slow->val);

    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(307)
    cases = []
    cases.append(("样例", "5\n1 2 3 4 5\n"))
    cases.append(("n=1", "1\n99\n"))
    cases.append(("n=4 偶数", "4\n10 20 30 40\n"))
    for _ in range(3):
        cases.append(("小规模随机", block([rng.randint(-1000, 1000) for _ in range(rng.randint(2, 30))])))
    cases.append(("n=10000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)])))
    cases.append(("n=20000", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)])))
    cases.append(("n=19999", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(19999)])))
    cases.append(("全部相同", block([8] * 20000)))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.split("\n")
    n = int(lines[0])
    vals = list(map(int, lines[1].split()))[:n]
    return "%d\n" % vals[n // 2]
""",
}

L08 = {
    "chapter": "list",
    "slug": "l08-josephus",
    "order": 8,
    "title": "约瑟夫环（循环链表）",
    "difficulty": 4,
    "tags": ["链表", "循环链表", "模拟"],
    "summary": "围成一圈数数，数到 k 的人出圈，用循环链表模拟整个过程。",
    "time_limit_ms": 1000,
    "constraints": [
        "`1 <= n <= 5000`",
        "`1 <= k <= 5000`",
        "编号为 1 到 n，从 1 号开始数",
        "数到第 k 个人时该人出圈，下一个人从 1 重新开始数",
    ],
    "out_of_scope": [
        "不需要处理 n 或 k 为 0",
        "输出的是出圈顺序，不是最后剩下的人",
        "不需要考虑多组数据",
    ],
    "hints": [
        "把链表首尾相接：`tail->next = head`，形成一个环",
        "每轮先走 `k-1` 步，此时 `p->next` 就是要删除的人",
        "删除时 `q = p->next; p->next = q->next; free(q);`，注意 n = 1 的特殊情况",
    ],
    "scales": ["样例（5 人，k = 2）", "n = 1 与 k = 1", "n ≤ 20 的随机数据",
               "n = 2000 的随机数据", "n = 5000 的随机数据"],
    "samples": [{"input": "5 2\n", "output": "2 4 1 5 3\n"}],
    "statement": r"""
## 题目描述

$n$ 个人围成一圈，编号 $1$ 到 $n$。从 $1$ 号开始报数，报到 $k$ 的人出圈，下一个人重新从 $1$ 开始报数，直到所有人都出圈。

请按出圈顺序输出每个人的编号。

## 输入格式

一行两个整数 $n$、$k$。

## 输出格式

一行 $n$ 个整数，表示出圈顺序。

## 说明

请使用循环单链表模拟，不要用数组直接删除。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

int main(void) {
    int n, k;
    if (scanf("%d %d", &n, &k) != 2) return 0;
    Node *head = NULL, *tail = NULL;
    for (int i = 1; i <= n; i++) {
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return 0;
        node->val = i;
        node->next = NULL;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            tail = node;
        }
    }
    tail->next = head;  /* 首尾相接 */

    Node *prev = tail;
    Node *cur = head;
    for (int removed = 0; removed < n; removed++) {
        for (int step = 1; step < k; step++) {
            prev = cur;
            cur = cur->next;
        }
        printf("%d%c", cur->val, removed + 1 == n ? '\n' : ' ');
        prev->next = cur->next;
        Node *next = cur->next;
        free(cur);
        cur = next;
    }
    return 0;
}
""",
    "gen": r"""
import random


def generate():
    rng = random.Random(308)
    cases = []
    cases.append(("样例", "5 2\n"))
    cases.append(("n=1", "1 1\n"))
    cases.append(("k=1", "6 1\n"))
    cases.append(("k 大于 n", "5 12\n"))
    for _ in range(3):
        cases.append(("小规模随机", "%d %d\n" % (rng.randint(2, 20), rng.randint(1, 20))))
    cases.append(("n=2000", "%d %d\n" % (2000, rng.randint(1, 2000))))
    cases.append(("n=5000", "%d %d\n" % (5000, rng.randint(1, 5000))))
    cases.append(("n=5000 k=2", "5000 2\n"))
    return cases
""",
    "brute": r"""
def solve(text):
    n, k = map(int, text.split())
    people = list(range(1, n + 1))
    idx = 0
    out = []
    while people:
        idx = (idx + k - 1) % len(people)
        out.append(str(people.pop(idx)))
    return " ".join(out) + "\n"
""",
}

L09 = {
    "chapter": "list",
    "slug": "l09-doubly-linked",
    "order": 9,
    "title": "双向链表的插入与删除",
    "difficulty": 4,
    "tags": ["链表", "双向链表", "prev/next"],
    "summary": "同时维护 prev 和 next，练习双向链表插入、删除以及反向遍历。",
    "time_limit_ms": 1500,
    "constraints": [
        "`1 <= n, q <= 5000`",
        "链表中所有值互不相同，范围是 `1` 到 `10^9`",
        "`L x y` / `R x y` / `D x` 中的 x 一定存在，新值 y 不与任何结点重复",
        "`Q k` 保证 k 不超过当前长度",
        "操作后链表长度至少为 1",
    ],
    "out_of_scope": [
        "不需要判断 x 是否存在",
        "不需要处理删除后链表为空",
        "下标从 1 开始计数",
    ],
    "hints": [
        "每个结点保存 `prev` 和 `next`，插入时要改四处指针",
        "在 x 左侧插入：先处理 `x->prev`，再处理 x 的 prev 指针，最后让 x->prev = 新结点",
        "删除时要记得更新 `head`/`tail`；最后从 `tail` 沿 `prev` 反向输出验证",
    ],
    "scales": ["样例（5 次操作）", "n = 1 与只查询", "n、q ≤ 30 的随机操作",
               "n = q = 2000 的随机操作", "n = q = 5000 的随机操作"],
    "samples": [
        {"input": "4 5\n10 20 30 40\nQ 2\nL 20 15\nR 30 35\nD 10\nQ 5\n",
         "output": "20\n40\n15 20 30 35 40\n40 35 30 20 15\n"},
    ],
    "statement": r"""
## 题目描述

维护一条双向链表，支持四种操作：

- `L x y`：在值为 $x$ 的结点左边插入值为 $y$ 的新结点；
- `R x y`：在值为 $x$ 的结点右边插入值为 $y$ 的新结点；
- `D x`：删除值为 $x$ 的结点；
- `Q k`：输出第 $k$ 个结点的值（从 1 开始）。

## 输入格式

第一行两个整数 $n$、$q$。

第二行 $n$ 个整数，表示初始链表。

接下来 $q$ 行，每行一条操作。

## 输出格式

先按顺序输出每次 `Q` 的答案，每行一个整数。

然后输出两行：最终链表从前往后的顺序，以及从后往前的顺序，元素之间用空格分隔。

## 说明

请用 `Node` 的 `prev`/`next` 双向指针实现，不要用数组。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *prev;
    struct Node *next;
} Node;

static Node *head = NULL;
static Node *tail = NULL;
static int size = 0;

Node *find_node(int x) {
    for (Node *p = head; p != NULL; p = p->next) {
        if (p->val == x) return p;
    }
    return NULL;
}

Node *new_node(int v) {
    Node *node = malloc(sizeof(Node));
    if (node == NULL) return NULL;
    node->val = v;
    node->prev = node->next = NULL;
    return node;
}

void insert_before(Node *pos, int v) {
    Node *node = new_node(v);
    if (node == NULL) return;
    node->next = pos;
    node->prev = pos->prev;
    if (pos->prev != NULL) pos->prev->next = node;
    else head = node;
    pos->prev = node;
    size++;
}

void insert_after(Node *pos, int v) {
    Node *node = new_node(v);
    if (node == NULL) return;
    node->prev = pos;
    node->next = pos->next;
    if (pos->next != NULL) pos->next->prev = node;
    else tail = node;
    pos->next = node;
    size++;
}

void delete_node(int x) {
    Node *p = find_node(x);
    if (p == NULL) return;
    if (p->prev != NULL) p->prev->next = p->next;
    else head = p->next;
    if (p->next != NULL) p->next->prev = p->prev;
    else tail = p->prev;
    free(p);
    size--;
}

int query(int k) {
    Node *p = head;
    for (int i = 1; i < k && p != NULL; i++) p = p->next;
    return p != NULL ? p->val : -1;
}

int main(void) {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    for (int i = 0; i < n; i++) {
        int x;
        if (scanf("%d", &x) != 1) return 0;
        Node *node = new_node(x);
        if (node == NULL) return 0;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            node->prev = tail;
            tail = node;
        }
        size++;
    }
    for (int i = 0; i < q; i++) {
        char op[4];
        if (scanf("%3s", op) != 1) return 0;
        if (op[0] == 'L' || op[0] == 'R') {
            int x, y;
            if (scanf("%d %d", &x, &y) != 2) return 0;
            Node *p = find_node(x);
            if (p == NULL) continue;
            if (op[0] == 'L') insert_before(p, y);
            else insert_after(p, y);
        } else if (op[0] == 'D') {
            int x;
            if (scanf("%d", &x) != 1) return 0;
            delete_node(x);
        } else {
            int k;
            if (scanf("%d", &k) != 1) return 0;
            printf("%d\n", query(k));
        }
    }
    int first = 1;
    for (Node *p = head; p != NULL; p = p->next) {
        if (!first) putchar(' ');
        printf("%d", p->val);
        first = 0;
    }
    putchar('\n');
    first = 1;
    for (Node *p = tail; p != NULL; p = p->prev) {
        if (!first) putchar(' ');
        printf("%d", p->val);
        first = 0;
    }
    putchar('\n');
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
""",
    "gen": r"""
import random


def build_case(rng, n, q):
    vals = rng.sample(range(1, 10 ** 9), n)
    current = list(vals)
    used = set(vals)
    ops = []
    for _ in range(q):
        r = rng.random()
        if r < 0.25 and len(current) > 0:
            x = rng.choice(current)
            while True:
                y = rng.randint(1, 10 ** 9)
                if y not in used:
                    used.add(y)
                    break
            current.insert(current.index(x), y)
            ops.append("L %d %d" % (x, y))
        elif r < 0.5 and len(current) > 0:
            x = rng.choice(current)
            while True:
                y = rng.randint(1, 10 ** 9)
                if y not in used:
                    used.add(y)
                    break
            current.insert(current.index(x) + 1, y)
            ops.append("R %d %d" % (x, y))
        elif r < 0.7 and len(current) > 1:
            x = rng.choice(current)
            current.remove(x)
            ops.append("D %d" % x)
        else:
            k = rng.randint(1, len(current))
            ops.append("Q %d" % k)
    lines = ["%d %d" % (n, q), " ".join(map(str, vals))]
    lines.extend(ops)
    return "\n".join(lines) + "\n", current, ops


def generate():
    rng = random.Random(309)
    cases = []
    cases.append(("样例", "4 5\n10 20 30 40\nQ 2\nL 20 15\nR 30 35\nD 10\nQ 5\n"))
    cases.append(("n=1 只查询", "1 3\n42\nQ 1\nL 42 7\nQ 1\n"))
    cases.append(("只在左侧插入", "3 3\n1 2 3\nL 1 0\nL 2 9\nQ 4\n"))
    for _ in range(3):
        text, cur, ops = build_case(rng, rng.randint(2, 20), rng.randint(5, 30))
        cases.append(("小规模随机", text))
    for _ in range(2):
        text, cur, ops = build_case(rng, 2000, 2000)
        cases.append(("n=q=2000", text))
    text, cur, ops = build_case(rng, 5000, 5000)
    cases.append(("n=q=5000", text))
    text, cur, ops = build_case(rng, 5000, 5000)
    cases.append(("n=q=5000 第二次", text))
    return cases
""",
    "brute": r"""
def solve(text):
    lines = text.strip().split("\n")
    n, q = map(int, lines[0].split())
    cur = list(map(int, lines[1].split()))[:n]
    answers = []
    for i in range(q):
        parts = lines[2 + i].split()
        if parts[0] == "L":
            x, y = int(parts[1]), int(parts[2])
            cur.insert(cur.index(x), y)
        elif parts[0] == "R":
            x, y = int(parts[1]), int(parts[2])
            cur.insert(cur.index(x) + 1, y)
        elif parts[0] == "D":
            cur.remove(int(parts[1]))
        else:
            answers.append(str(cur[int(parts[1]) - 1]))
    return ("\n".join(answers) + "\n" + " ".join(map(str, cur)) + "\n"
            + " ".join(map(str, reversed(cur))) + "\n")
""",
}

L10 = {
    "chapter": "list",
    "slug": "l10-merge-sort-list",
    "order": 10,
    "title": "链表归并排序",
    "difficulty": 5,
    "tags": ["链表", "归并排序", "递归", "快慢指针"],
    "summary": "在链表上做归并排序：快慢指针找中点、递归排序、再合并。",
    "time_limit_ms": 2000,
    "constraints": [
        "`1 <= n <= 20000`",
        "`-10^9 <= a[i] <= 10^9`",
        "要求时间复杂度 O(n log n)，不能使用插入排序",
        "数据中包含完全逆序的测试点",
    ],
    "out_of_scope": [
        "不要求稳定排序",
        "不需要处理环",
        "不需要输出中间过程",
    ],
    "hints": [
        "用快慢指针把链表从中间断开：`slow->next = NULL`",
        "递归排序左右两半，再调用已经写过的 `merge` 合并",
        "注意递归终止条件：空链表或单结点直接返回",
    ],
    "scales": ["样例（n = 6）", "n = 1 与 n = 2", "n ≤ 20 的随机数据", "n = 10000 的随机数据",
               "n = 20000 的逆序 / 随机数据"],
    "samples": [{"input": "6\n3 1 4 1 5 9\n", "output": "1 1 3 4 5 9\n"}],
    "statement": r"""
## 题目描述

读入 $n$ 个整数建立单链表，用归并排序把它按从小到大排序后输出。

## 输入格式

第一行一个整数 $n$。

第二行 $n$ 个整数。

## 输出格式

一行 $n$ 个整数，按升序排列。

## 说明

要求：快慢指针找中点 + 递归 + 合并两条有序链表，整体复杂度 $O(n \log n)$。
""",
    "solution": r"""
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

Node *merge(Node *a, Node *b) {
    Node dummy;
    dummy.val = 0;
    dummy.next = NULL;
    Node *tail = &dummy;
    while (a != NULL && b != NULL) {
        if (a->val <= b->val) {
            tail->next = a;
            a = a->next;
        } else {
            tail->next = b;
            b = b->next;
        }
        tail = tail->next;
    }
    tail->next = (a != NULL) ? a : b;
    return dummy.next;
}

Node *merge_sort(Node *head) {
    if (head == NULL || head->next == NULL) return head;
    Node *slow = head, *fast = head->next;
    while (fast != NULL && fast->next != NULL) {
        slow = slow->next;
        fast = fast->next->next;
    }
    Node *mid = slow->next;
    slow->next = NULL;
    Node *left = merge_sort(head);
    Node *right = merge_sort(mid);
    return merge(left, right);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Node *head = NULL, *tail = NULL;
    for (int i = 0; i < n; i++) {
        int x;
        if (scanf("%d", &x) != 1) return 0;
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return 0;
        node->val = x;
        node->next = NULL;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            tail = node;
        }
    }
    head = merge_sort(head);
    for (Node *p = head; p != NULL; p = p->next) {
        printf("%d%c", p->val, p->next == NULL ? '\n' : ' ');
    }
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}
""",
    "gen": r"""
import random


def block(vals):
    return "%d\n%s\n" % (len(vals), " ".join(map(str, vals)))


def generate():
    rng = random.Random(310)
    cases = []
    cases.append(("样例", "6\n3 1 4 1 5 9\n"))
    cases.append(("n=1", "1\n-5\n"))
    cases.append(("n=2 逆序", "2\n9 1\n"))
    for _ in range(3):
        cases.append(("小规模随机", block([rng.randint(-10 ** 9, 10 ** 9)
                                       for _ in range(rng.randint(3, 30))])))
    cases.append(("n=10000 随机", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(10000)])))
    cases.append(("n=20000 随机", block([rng.randint(-10 ** 9, 10 ** 9) for _ in range(20000)])))
    cases.append(("n=20000 完全逆序", block(list(range(20000, 0, -1)))))
    cases.append(("n=20000 全部相同", block([7] * 20000)))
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

PROBLEMS = [L01, L02, L03, L04, L05, L06, L07, L08, L09, L10]

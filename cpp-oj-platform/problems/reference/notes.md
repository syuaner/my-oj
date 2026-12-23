# 引用与 const

## 本章导读

在 C 语言里，只要涉及「在函数里修改外部变量」「避免拷贝大结构体」「在函数里修改链表头指针」，唯一的工具就是指针——从一级指针 `int*` 一路写到令人头晕的二级指针 `Node**`，调用处满屏的 `&`，函数里满屏的 `*` 和 `(*head)->next`。

C++ 引入的**引用（Reference）**并不是要消灭指针，而是把「**必非空、不改指向、只做别名**」这一最常见场景从指针里抽离出来，用更直观、更安全的语法表达。配合更严格的 `const` 修饰体系，你可以仅凭函数签名就向编译器和阅读者清楚地声明：

- 参数是「只读零拷贝」（`const T&`）还是「会原地修改」（`T&`）；
- 返回值能否放在等号左侧作为左值（`int&`）；
- 指针本身不可变（`int* const`）还是指向的内容不可变（`const int*`）；
- 如何用指针引用 `Node*&` 优雅替代 C 语言的二级指针 `Node**`。

本章 7 道题全部采用**函数题**模式，并通过编译期 `static_assert` 严格校验函数签名（其中两道链表题还启用了 `memcheck` 内存泄漏检测），帮你彻底吃透引用与 `const`。

---

## 核心概念

### 1. 左值引用（`T&`）：对象的别名

左值引用就是给一个已存在的对象起别名，它不是独立的新对象，对引用的任何读写都直接作用于原对象：

```cpp
int x = 10;
int& ref = x; // 声明时必须初始化，且绑定后终身不能改绑到其他变量
ref = 20;     // x 也变成 20
```

引用与指针的核心差异：
- **必须初始化**：不存在未初始化的「野引用」，也不存在合法的「空引用」；
- **不可改绑**：给 `ref = y` 赋值是在修改 `x` 的值，而不是让 `ref` 改绑到 `y`；
- **无需解引用**：直接像普通变量一样使用，语法干净。

作为函数形参时，非 `const` 引用最常见的两大用途是：
1. **就地修改实参**（如 `void mySwap(int& a, int& b)`）；
2. **充当输出参数**（如 `void minMax(const int* arr, int n, int& mn, int& mx)`），一次遍历同时「带回」最小值与最大值。

### 2. `const` 引用（`const T&`）：只读零拷贝

传递 `std::string` 或大型结构体时，按值传递 `std::string s` 会触发整份深拷贝；而写 `const std::string& s` 有三重好处：

- **零拷贝**：底层只传地址，不复制字符串内容；
- **只读保护**：函数内任何试图修改 `s` 的代码都会在编译期报错；
- **能绑定临时对象与字面量**：普通引用 `std::string&` 只能绑定具名左值变量，而 `const std::string&` 可以直接接收 `countVowels("hello")` 或 `countVowels(a + b)`。

```cpp
int countVowels(const std::string& s); // 只读：零拷贝，且可传临时串
void toUpperInPlace(std::string& s);   // 写入：直接原地修改调用方的 s
```

> **经验法则**：对于 `int`、`double`、指针等小型内置类型直接按值传；对于 `std::string`、`std::vector` 等大对象，只读用 `const T&`，需要修改用 `T&`。

### 3. 返回左值引用（`T&`）

如果函数返回一个仍然存活的对象（如外部传入数组的元素、类的数据成员）的引用，那么该函数调用表达式本身就是一个**左值**，可以直接放在赋值运算符左边：

```cpp
int& at(int* arr, int n, int idx) {
    if (idx < 0 || idx >= n) return arr[0];
    return arr[idx];
}

int& maxRef(int* arr, int n) {
    int best = 0;
    for (int i = 1; i < n; ++i) {
        if (arr[i] > arr[best]) best = i; // 严格大于保证多个最大值取最靠前
    }
    return arr[best];
}

// 调用方可以直接写入：
at(a, n, 2) += 10;
maxRef(a, n) = 0;
```

> **红线警告**：绝对不要返回函数内**局部变量**的引用！函数返回后局部变量即被销毁，返回其引用会制造悬空引用（Dangling Reference），属于未定义行为。

### 4. 指针的引用（`Node*&`）：替代二级指针

当函数需要修改调用方的指针变量本身（例如给单链表头插节点、删除头节点、反转链表后更新 `head`），C 语言必须传二级指针 `Node** head`；C++ 只需写**指针的引用** `Node*& head`：

```cpp
void pushFront(Node*& head, int v) {
    head = new Node{v, head}; // 直接改写调用方的 head，无需 *head
}

void popFront(Node*& head) {
    if (head == nullptr) return;
    Node* old = head;
    head = head->next;
    delete old;
}
```

对比不需要改 `head` 的函数（例如只读查找中点 `Node* middle(Node* head)`），只传普通指针 `Node*` 即可：从形参列表一眼就能分辨函数会不会改表头。

原地反转与快慢指针找中点的标准模板：

```cpp
void reverseList(Node*& head) {
    Node* prev = nullptr;
    Node* cur = head;
    while (cur != nullptr) {
        Node* nxt = cur->next; // 1. 先保存后继，防止断链
        cur->next = prev;      // 2. 反转当前节点指向
        prev = cur;            // 3. 同步前移
        cur = nxt;
    }
    head = prev;               // 4. 通过指针引用写回新表头
}

Node* middle(Node* head) {
    Node* slow = head;
    Node* fast = head;
    while (fast != nullptr && fast->next != nullptr) {
        slow = slow->next;
        fast = fast->next->next;
    }
    return slow; // 偶数长度 2k 时停在下标 k（后半段第一个节点）
}
```

### 5. `const` 与指针的三种位置（从右向左读）

判断 `const` 究竟锁住了「指针指向的内容」还是「指针变量本身」，记住**以 `*` 为界、从右向左读**：

| 声明写法 | 等价写法 | 读法 | 能否改 `*p`（内容） | 能否改 `p`（指向） | 术语 |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `const int* p` | `int const* p` | 指向 `const int` 的指针 | 不能 | 能（如 `++p`） | 底层 `const` |
| `int* const p` | — | 指向 `int` 的常量指针 | 能（如 `p[i] = v`） | 不能（`++p` 报错） | 顶层 `const` |
| `const int* const p` | `int const* const p` | 指向 `const int` 的常量指针 | 不能 | 不能 | 双重 `const` |

结合 `r06-const-pointer` 中的三个典型函数：
- `int sum(const int* begin, const int* end)`：内容只读但指针可在半开区间 `[begin, end)` 内移动，因此用 `const int*`。
- `void fill(int* const p, int n, int v)`：指针本身固定不动但内容可写，因此用 `int* const`（注意：形参上的顶层 `const` 仅在函数体内生效，在 C++ 函数类型中会被忽略）。
- `const char* findChar(const char* s, char c)`：参数与返回值均带底层 `const`，确保调用方无法通过返回值偷偷修改只读字符串。

```cpp
int x = 10, y = 20;
const int* p1 = &x;       // 底层 const：可改指向，不可改 *p1
p1 = &y;                  // OK
// *p1 = 30;              // 编译错误

int* const p2 = &x;       // 顶层 const：可改 *p2，不可改指向
*p2 = 30;                 // OK
// p2 = &y;               // 编译错误
```

---

## C 与 C++ 写法对照

| 常见场景 | C 语言写法 | C++ 推荐写法 | 核心改进 |
| :--- | :--- | :--- | :--- |
| 交换两变量 | `swap(&a, &b)`（形参 `int*`） | `mySwap(a, b)`（形参 `int&`） | 调用端无 `&`，函数内无 `*`，天然非空 |
| 多值输出 | `minMax(a, n, &mn, &mx)` | `minMax(a, n, mn, mx)`（`int&`） | 接口整洁，杜绝传 `NULL` 崩溃 |
| 只读大对象 | `const struct S *p` 或 `const char *s` | `const std::string& s` | 零拷贝、可绑字面量、语法像普通值 |
| 修改查找到的元素 | `*maxPtr(a, n) = 0;` | `maxRef(a, n) = 0;` | 函数调用直接作左值，与 `a[i]` 一致 |
| 修改链表头指针 | `pushFront(&head, v)`（`Node**`） | `pushFront(head, v)`（`Node*&`） | 告别 `*head` 与 `(*head)->next` |
| 节点内存管理 | `malloc(sizeof(Node))` / `free(p)` | `new Node{v, head}` / `delete p` | 类型安全，支持花括号直接初始化 |
| 空指针字面量 | `NULL` 或 `0` | `nullptr` | 类型安全，不与整数 `0` 混淆 |

---

## 常见错误与判题提示

1. **用异或写 `mySwap` 导致自交换清零**
   写 `a ^= b; b ^= a; a ^= b;` 时，一旦调用 `mySwap(a[i], a[i])`，`a` 与 `b` 绑定同一块内存，第一步就会把它异或成 `0`。始终使用临时变量 `int tmp = a; a = b; b = tmp;`。
2. **忘记在函数内初始化输出参数**
   在 `minMax` 中若误以为调用方已把 `mn` 设为 `INT_MAX`，一旦判题机传入干扰初值就会 WA。务必在进入函数后先写 `mn = mx = arr[0];`。
3. **函数签名与接口差一个 `const` 或 `&`**
   本章判题机使用了 `static_assert(std::is_same_v<...>)` 强校验签名：例如把 `const std::string&` 写成 `std::string`，或把 `Node*&` 写成 `Node*`，会直接触发编译失败并给出清晰的中文错误提示。
4. **在链表题里重复定义 `struct Node`**
   `r05` 与 `r07` 的 `harness.cpp` 已经提前定义了 `struct Node { int val; Node* next; };`，你在提交代码里只需直接使用 `Node`，不要再次定义它，否则会出现 `redefinition of 'struct Node'` 编译错误。
5. **链表头删忘记 `delete` 或反转时偷偷 `new` 却未释放**
   `r05` 和 `r07` 开启了 `memcheck` 内存检测：忘记释放已移除节点会输出「内存泄漏」，重复释放或混用 `delete[]` 会直接中止判题。`reverseList` 应原地改写 `next` 指针，无需分配任何新节点。
6. **快慢指针找偶数链表中点的边界差一**
   当链表为 `10 -> 20 -> 30 -> 40` 时，从 `slow = head, fast = head` 出发，条件 `while (fast && fast->next)` 最终让 `slow` 停在 `30`（下标 `n / 2`，后半段第一个节点）。不要误写成 `fast->next->next != nullptr`。

---

## 本章题目与知识点对应

| 序号 | 题目 | 题型 | 难度 | 核心知识点 |
| :---: | :--- | :---: | :---: | :--- |
| r01 | `r01-swap-ref` 引用交换 mySwap | 函数题 | 入门 | `int&` 左值引用形参、自交换安全性 |
| r02 | `r02-minmax-out` 引用输出参数 minMax | 函数题 | 入门 | `const int*` 只读输入、`int&` 输出参数 |
| r03 | `r03-const-ref-string` const 引用与原地修改字符串 | 函数题 | 基础 | `const std::string&` 只读零拷贝 vs `std::string&` 原地修改 |
| r04 | `r04-return-ref` 返回引用：左值函数 at 与 maxRef | 函数题 | 进阶 | 返回 `int&` 作为左值赋值目标、越界回退与首个最大值 |
| r05 | `r05-ref-to-pointer` 指针引用：头插与头删链表 | 函数题 | 进阶 | `Node*&` 替代二级指针、`new`/`delete` 与内存泄漏检测 |
| r06 | `r06-const-pointer` const 与指针的三种位置 | 函数题 | 进阶 | `const int*`、`int* const`、`const char*`、半开区间 |
| r07 | `r07-reverse-list-ref` 指针引用综合：链表原地反转与中点 | 函数题 | 挑战 | 三指针原地反转（`Node*&`）、快慢指针找中点、`memcheck` |

# 第三章：new / delete 与动态内存

## 本章导读

在 C 语言中，程序在运行期向操作系统申请堆（heap）内存依赖库函数 `malloc`、`calloc`、`realloc` 和 `free`。它们只负责按字节数划拨原始内存，不关心类型，也不负责对象的构造与析构。进入 C++ 后，语言原生提供了 **`new` / `delete`** 以及数组版本 **`new[]` / `delete[]`** 运算符。它们不仅免去了繁琐的 `sizeof` 计算与强制类型转换，更关键的是与对象的构造、析构深度绑定——这是下一章“类与对象”以及现代 C++ RAII 机制的底层基础。

本章通过 6 道层层递进的练习，带你亲手用 `new` / `delete` 实现一维动态数组、二维动态数组、动态 C 字符串拼接、倍增扩容动态数组（`std::vector` 雏形）、单链表与循环链表。同时，平台内置的实时内存检查器 `memcheck` 会全程监控你的每一次堆分配与释放，严格拦截**内存泄漏**、**重复释放**与 **`new[]`/`delete` 混用**。

## 核心概念

### 1. 标量 `new`/`delete` 与数组 `new[]`/`delete[]`

C++ 将堆内存明确划分为“单个对象”和“对象数组”两种形态，申请与释放必须严格配对：

```cpp
// 1. 单个对象（标量）
int* p = new int(42);                  // 分配并初始化为 42
Node* node = new Node{10, nullptr};    // C++11 聚合初始化
delete p;
delete node;

// 2. 动态数组
int* arr = new int[n];                 // 分配 n 个未初始化的 int
int* zeros = new int[n]{};             // 值初始化：全部元素置为 0
delete[] arr;
delete[] zeros;
```

**配对铁律**：
- `new T` 必须配 `delete p`；
- `new T[n]` 必须配 `delete[] p`。

即便对 `int`、`char` 等内置类型，混用 `new[]` 与 `delete` 依然属于未定义行为（UB）；在包含析构函数的类类型上混用，则会漏调析构函数甚至直接破坏堆管理器元数据。

### 2. `nullptr`、悬垂指针与二次释放

- C++11 引入了独立类型的空指针常量 `nullptr`，取代 C 语言的宏 `NULL`（通常展开为整型 `0`，在函数重载时会引发 `void f(int)` 与 `void f(int*)` 的二义性）。
- 对 `nullptr` 调用 `delete` 或 `delete[]` 是 C++ 标准明确保证**安全且无操作**的，因此不需要写冗余的 `if (p != nullptr) delete p;`。
- 当一个指针被 `delete` 后，如果该指针变量还会继续存在（例如结构体成员 `v.data` 或链表头指针 `head`），应立即将其置为 `nullptr`：

```cpp
delete[] v.data;
v.data = nullptr;   // 防止成为悬垂指针，也保证再次 destroy(v) 安全
v.size = 0;
v.cap = 0;
```

若不置空，后续再次 `delete[] v.data` 会触发**二次释放（double free）**并立即崩溃。

### 3. 动态二维数组与逆序释放

用二级指针 `int**` 管理 $r \times c$ 二维数组时，内存由 `1 + r` 块独立的堆块组成：1 块存放行指针的数组 + $r$ 块存放每行元素的数组。

```cpp
// 申请：先外层行指针数组，再逐行申请
int** p = new int*[r];
for (int i = 0; i < r; ++i) {
    p[i] = new int[c]{};
}

// 释放：必须逆序！先逐行释放，最后释放外层指针数组
for (int i = 0; i < r; ++i) {
    delete[] p[i];
}
delete[] p;
```

如果先写了 `delete[] p;`，外层数组被回收后就再也无法合法访问 `p[i]`，导致 $r$ 行内存全部泄漏。

### 4. 没有 `realloc` 时的倍增扩容策略

C++ 没有提供 `renew[]` 来原地扩大 `new[]` 分配的数组。手动扩容必须严格按以下三步进行：

```cpp
if (v.size == v.cap) {
    int newCap = (v.cap == 0) ? 1 : v.cap * 2;
    int* nd = new int[newCap];         // 1. 申请更大的新缓冲区
    for (int i = 0; i < v.size; ++i) {
        nd[i] = v.data[i];             // 2. 迁移旧元素
    }
    delete[] v.data;                   // 3. 释放旧缓冲区
    v.data = nd;
    v.cap = newCap;
}
```

为什么要**翻倍扩容**（`0 -> 1 -> 2 -> 4 -> 8 ...`）而不是每次加 1？
- 每次加 1：插入 $n$ 个元素会触发 $n$ 次 `new[]` 和约 $n^2 / 2$ 次元素拷贝，时间复杂度退化为 $O(n^2)$。
- 容量翻倍：插入 $n$ 个元素总共只需要 $\lceil \log_2 n \rceil + 1$ 次 `new[]`，累计拷贝元素总数不超过 $2n$，均摊每次 `push` 为 $O(1)$。这正是 `std::vector` 背后的核心原理。

### 5. 指针引用 `Node*&` 与链表安全释放

在单链表的表头插入、删除、清空等操作中，函数需要修改调用方的 `head` 指针本身。C++ 的指针引用 `Node*& head` 让你不必再写 C 语言的二级指针 `Node** head`：

```cpp
void clear(Node*& head) {
    while (head != nullptr) {
        Node* nxt = head->next;  // 关键：先保存下一个结点地址
        delete head;             // 再释放当前结点
        head = nxt;              // 推进头指针
    }
}
```

如果写成先 `delete head;` 再 `head = head->next;`，就构成了典型的**释放后使用（use-after-free）**漏洞。

### 6. 循环链表与尾结点清理

在约瑟夫环等循环链表问题中，维护指向当前报数者前一个结点的指针 `prev` 能让删除操作保持 $O(1)$：

```cpp
Node* target = prev->next;
prev->next = target->next;
delete target;
```

循环结束时圈内还剩最后 1 个幸存结点（此时 `prev->next == prev`），**务必先取出 `int ans = prev->id;`，再 `delete prev;` 后返回 `ans`**，否则每次调用都会泄漏 1 块内存。

## C 与 C++ 写法对照

| 场景 | C 语言写法 | C++ 写法 | 核心优势 |
| :--- | :--- | :--- | :--- |
| 分配单个结点 | `Node* p = (Node*)malloc(sizeof(Node));` | `Node* p = new Node{v, nxt};` | 无需计算字节数、无需强转、一步完成初始化 |
| 分配清零数组 | `int* a = (int*)calloc(n, sizeof(int));` | `int* a = new int[n]{};` | 类型安全，可直接值初始化为 0 |
| 释放单个/数组 | 统一 `free(p);` | `delete p;` / `delete[] a;` | 语义明确，支持类对象析构函数自动调用 |
| 空指针表示 | `NULL` | `nullptr` | 独立空指针类型，彻底消除整型重载二义性 |
| 动态数组扩容 | `realloc(p, newCap * sizeof(int))` | `new[]` + 拷贝 + `delete[]` | 兼容带构造/析构的 C++ 类类型 |
| 修改链表头指针 | `void clear(Node** head)` | `void clear(Node*& head)` | 省去大量 `*head` 解引用，代码更清晰不易错 |
| 分配失败处理 | 返回 `NULL`（易被忽略） | 抛出 `std::bad_alloc` 异常 | 失败不会被静默吞掉 |

## 常见错误与判题提示

1. **`new[]` 分配却用 `delete` 释放**
   - 判题提示：`[内存检查] new[] 分配的内存必须用 delete[] 释放`。
   - 排查：凡是带中括号申请的 `new T[n]`，释放处必须带中括号 `delete[] p`。
2. **内存泄漏（漏释放部分堆块）**
   - 判题提示：`内存泄漏：还有 N 块内存没有 delete`。
   - 错误 vs 正确示例：
     ```cpp
     // 错误：扩容后忘了 delete[] v.data，旧数组全部泄漏
     v.data = nd;
     v.cap = newCap;

     // 正确：先释放旧数组，再接管新数组
     delete[] v.data;
     v.data = nd;
     v.cap = newCap;
     ```
   - 另一个高发点是 `m06-josephus-list` 循环结束后忘记 `delete` 最后剩下的幸存结点。
3. **重复释放（Double Free）**
   - 判题提示：`[内存检查] 同一块内存被 delete 了两次`。
   - 排查：`destroy(v)`、`clear(head)` 释放完毕后必须把指针设为 `nullptr`，因为判题机会刻意连续调用两次以检验幂等性。
4. **C 字符串漏算 `'\0'` 结尾符**
   - 拼接长度 `la` 和 `lb` 的 C 字符串必须分配 `new char[la + lb + 1]`，并确保末尾写入 `'\0'`；少分配 1 字节的越界写会破坏堆内存边界导致段错误。
5. **线性扩容导致分配次数超标**
   - 在 `m04-grow-array` 中，判题机会检查 `scope.allocs() <= 2 * ceil(log2(max_size)) + 5`，若每次只加 1 或加固定步长会被直接判错。
6. **提交前的内存安全自查清单**
   - 是否存在任何 `malloc` / `calloc` / `realloc` / `free` 调用？（本章全部禁止）
   - 每一处 `new` 是否都能在函数退出或销毁函数中找到对应的 `delete`？
   - 每一处 `new[]` 是否都严格配对 `delete[]`？
   - 释放结构体或链表头指针后，是否及时置为 `nullptr`？
   - 释放链表结点时，是否先用局部指针保存 `cur->next` 再执行 `delete cur`？
   - 动态二维数组是否遵循“先逐行 `delete[] p[i]`，最后 `delete[] p`”的逆序释放？
   - 提前 `return` 的异常/边界分支是否遗漏了已申请内存的清理？

### 完整排查示例：为什么不能在释放后继续解引用？

```cpp
// 危险写法（use-after-free）：delete head 后 head 指向的内存已归还系统
for (Node* p = head; p != nullptr; p = p->next) {
    delete p;  // p 已失效，下轮循环执行 p->next 属于未定义行为！
}

// 安全写法：先缓存后继指针，再释放当前结点
Node* p = head;
while (p != nullptr) {
    Node* nxt = p->next;
    delete p;
    p = nxt;
}
head = nullptr;
```

## 本章题目与知识点对应

| 题号 | 题目名称 | 难度 | 核心知识点 |
| :--- | :--- | :--- | :--- |
| `m01-new-array` | 动态一维数组与排序 | 入门 | `new int[n]`、`delete[]`、`std::sort(a, a + n)` |
| `m02-new-2d` | `new[]` 动态二维数组 | 基础 | 二级指针 `int**`、逐行 `new int[c]{}`、逆序 `delete[]` |
| `m03-concat-new` | 动态拼接 C 字符串 | 基础 | `new char[la + lb + 1]`、`'\0'` 预留、堆所有权移交 |
| `m04-grow-array` | 手写倍增动态数组 | 进阶 | 翻倍扩容策略、三步迁移释放、均摊 $O(1)$ 复杂度 |
| `m05-list-new` | `new / delete` 单链表 | 进阶 | 结点动态分配、指针引用 `Node*&`、防 use-after-free |
| `m06-josephus-list` | 循环链表约瑟夫环 | 挑战 | 循环链表构造、前驱指针删除、边出列边释放与尾结点清理 |

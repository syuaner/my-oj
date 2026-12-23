# 智能指针与移动语义

## 本章导读

在 C 语言中，动态内存管理几乎完全依赖程序员的自律：每次 `malloc` 都必须记住在所有退出路径上精确配对一次 `free`。一旦程序涉及**所有权转移**、**多处共享**、**提前 `return`** 或**异常抛出**，就极易陷入三类经典灾难：
- **内存泄漏（Memory Leak）**：忘记释放，堆内存只增不减；
- **悬空指针（Dangling Pointer）**：内存已释放，但别处仍保留着旧地址并继续解引用；
- **重复释放（Double Free）**：同一块内存被释放两次，直接触发未定义行为或进程崩溃。

现代 C++（C++11/14 起）通过 **RAII（资源获取即初始化）**、**智能指针**与**移动语义**从根本上重塑了资源管理方式：
- 用栈对象的生命周期自动绑定堆资源的释放，离开作用域即自动析构；
- 用 `std::unique_ptr`、`std::shared_ptr`、`std::weak_ptr` 把“谁拥有这块内存”直接写进类型系统，让编译器在编译期拦截误用；
- 用右值引用（`T&&`）与 `std::move` 实现 $O(1)$ 零堆分配的资源转移，把“必须深拷贝”的开销降到最低。

学完本章后，你在日常 C++ 开发中应尽量做到**零裸 `new`/`delete`**，仅在实现底层容器或封装系统资源时手写**五法则（Rule of Five）**。

## 核心概念

### 1. RAII 与所有权语义

RAII（Resource Acquisition Is Initialization）的核心思想是：**在构造函数中获取资源，在析构函数中释放资源**。由于 C++ 保证局部对象在离开作用域（无论是正常执行结束、中途 `return` 还是发生异常栈展开）时必然调用析构函数，因此资源释放不再依赖人工记忆。

在现代 C++ 中，写下每一个指针前都应先回答一个问题——**谁拥有这块内存？**
- **独占所有权**：同一时刻只能有一个所有者 -> `std::unique_ptr<T>`
- **共享所有权**：多个所有者共同决定对象何时销毁 -> `std::shared_ptr<T>`
- **非拥有观察者**：只观察、不延长生命周期 -> `std::weak_ptr<T>`（配合 `shared_ptr` 防悬空）或裸指针 `T*` / 引用 `T&`（前提是调用方保证被观察对象存活时间更长）

### 2. `std::unique_ptr` 与 `std::make_unique`

`std::unique_ptr<T>` 是**零额外运行时开销**的独占智能指针（其 `sizeof` 通常与裸指针完全相同）：
- **禁止拷贝**：`auto p2 = p1;` 直接编译失败，从根源上杜绝两个指针同时释放同一块内存；
- **支持移动**：`auto p2 = std::move(p1);` 后，`p2` 接管堆对象，`p1` 自动变为 `nullptr`；
- **优先使用 `std::make_unique<T>(args...)`**（C++14）：避免裸写 `new`，既简洁又能避免复杂表达式中的异常安全隐患；
- **常用成员函数**：
  - `p.get()`：取出内部裸指针，仅用于**非拥有型只读/临时访问**（例如遍历链表），切勿拿去 `delete`；
  - `p.reset()`：立即销毁当前管理的对象并将 `p` 置为 `nullptr`；
  - `p.release()`：交出所有权并返回裸指针（不会释放内存，仅在对接传统 C API 时使用）。

```cpp
#include <memory>
#include <utility>

auto p1 = std::make_unique<int>(42);
// auto p2 = p1;                  // 编译错误：unique_ptr 禁止拷贝
auto p2 = std::move(p1);          // 合法：所有权转移给 p2，p1 变为 nullptr
int* raw = p2.get();              // 合法：仅观察，不拥有
p2.reset();                       // 立即释放内存
```

### 3. `std::shared_ptr` 与引用计数

当同一份堆对象需要被多个模块或容器共同持有时，使用 `std::shared_ptr<T>`：
- 内部维护一个**控制块（Control Block）**，记录**强引用计数**（可通过 `use_count()` 查看）与**弱引用计数**；
- 拷贝构造、拷贝赋值会使强引用计数 `+1`；
- 析构、重新指向其他对象或调用 `reset()` 会使强引用计数 `-1`；当强引用计数降为 `0` 时，自动调用析构函数并释放托管对象；
- 优先使用 `std::make_shared<T>(args...)`：一次堆分配即可同时分配对象与控制块，比 `std::shared_ptr<T>(new T(...))` 少一次 `malloc`/堆分配，缓存局部性也更好。

```cpp
auto a = std::make_shared<int>(100);  // use_count() == 1
auto b = a;                           // use_count() == 2
a.reset();                            // a 变为空，b.use_count() == 1
b.reset();                            // 强引用计数归零，堆上的 int 自动释放
```

### 4. `std::weak_ptr` 与打破循环引用

如果对象 A 用 `shared_ptr` 指向 B，同时 B 也用 `shared_ptr` 指向 A（例如树中的父子节点、双向链表或图中的回边），那么即使外部作用域释放了所有句柄，A 与 B 的强引用计数仍然互相维持在 `1`，永远无法归零——这就是**循环引用内存泄漏**。

标准解法是将“回指/非拥有”的一端改为 `std::weak_ptr<T>`：
- `weak_ptr` 观测由 `shared_ptr` 管理的对象，但**不增加强引用计数**；
- `weak_ptr` 没有 `*` 和 `->` 运算符，不能直接解引用，必须通过 `wp.lock()` 临时提升：
  - 若目标对象仍存活，`lock()` 返回一个非空的 `std::shared_ptr<T>`，在作用域内安全保护该对象不被提前销毁；
  - 若目标对象已销毁，`lock()` 返回空的 `std::shared_ptr<T>`。

```cpp
struct TreeNode {
    int id;
    std::weak_ptr<TreeNode> parent;                 // 弱引用父节点，打破循环引用
    std::vector<std::shared_ptr<TreeNode>> children; // 强引用子节点，由父拥有子
};

// 安全向上回溯父节点
if (auto p = cur->parent.lock()) {
    // p 是有效的 shared_ptr，可安全访问 p->id
}
```

### 5. 右值引用、移动语义与五法则

C++ 将表达式分为**左值（lvalue）**（有名字、可取地址的持久对象）与**右值（rvalue）**（临时对象、字面量、即将销毁的值）。
- `T&&` 表示**右值引用**，专门绑定到右值；
- `std::move(x)` 本身**不移动任何数据**，它只是执行一次无开销的类型转换（`static_cast<T&&>(x)`），告诉编译器“可以把 `x` 当作右值来窃取其内部资源”；
- 当一个类手动管理堆内存（如 `int* data_`）时，C++11 要求遵循**五法则（Rule of Five）**：一旦自定义了析构函数或拷贝操作，通常应同时完整定义以下 5 个特殊成员函数：
  1. 析构函数：`~Buffer()`
  2. 拷贝构造函数：`Buffer(const Buffer& other)`（深拷贝）
  3. 拷贝赋值运算符：`Buffer& operator=(const Buffer& other)`（深拷贝 + 自赋值保护）
  4. 移动构造函数：`Buffer(Buffer&& other) noexcept`（接管指针 + 置空源对象）
  5. 移动赋值运算符：`Buffer& operator=(Buffer&& other) noexcept`（自赋值保护 + 释放旧内存 + 接管指针 + 置空源对象）

移动构造与移动赋值应尽量标注 `noexcept`：标准库容器（如 `std::vector` 扩容搬迁元素）只有在确认移动不会抛出异常时，才会采用高效的移动而非保守地退化为深拷贝。

```cpp
Buffer& operator=(const Buffer& other) {
    if (this == &other) return *this;
    int* new_data = other.size_ > 0 ? new int[other.size_] : nullptr;
    if (other.size_ > 0) {
        std::copy(other.data_, other.data_ + other.size_, new_data);
    }
    delete[] data_;                    // 新内存分配成功后再释放旧内存，保证异常安全
    data_ = new_data;
    size_ = other.size_;
    return *this;
}

Buffer(Buffer&& other) noexcept
    : data_(other.data_), size_(other.size_) {
    other.data_ = nullptr;
    other.size_ = 0;
}

Buffer& operator=(Buffer&& other) noexcept {
    if (this == &other) return *this;  // 防止自移动赋值误删自身内存
    delete[] data_;                    // 先释放当前持有的旧内存
    data_ = other.data_;
    size_ = other.size_;
    other.data_ = nullptr;             // 置空源对象，避免二次释放
    other.size_ = 0;
    return *this;
}
```

### 6. 函数参数如何传递智能指针

很多初学者习惯把所有函数参数都写成 `std::shared_ptr<T>`，其实应根据“函数是否参与所有权管理”来选择：
- **仅读取或修改对象内容，不关心所有权**：直接传 `T&`、`const T&` 或非拥有裸指针 `T*` / `const T*`（例如链表只读遍历用 `head.get()`）。
- **接管独占所有权**：按值传 `std::unique_ptr<T>`，调用方必须显式写 `std::move(p)`，把所有权交出去的意图清晰暴露在调用点。
- **需要修改调用方的 `unique_ptr` 本身（如头插、头删、反转链表）**：传非 const 引用 `std::unique_ptr<T>&`。
- **需要共享所有权或延长对象生命周期**：传 `const std::shared_ptr<T>&` 并在需要时拷贝，或直接按值传 `std::shared_ptr<T>`。

### 7. 快速选型原则

1. 默认首选栈对象或标准容器（`std::vector`、`std::string`），根本不需要指针；
2. 必须动态分配且只有一个所有者时，首选 `std::unique_ptr` + `std::make_unique`；
3. 确需多个所有者共享生命周期时，才使用 `std::shared_ptr` + `std::make_shared`；
4. 存在双向引用或父子回指时，弱引用端务必使用 `std::weak_ptr` 并通过 `lock()` 安全访问；
5. 自己编写底层资源管理类时，严格遵守**五法则**并给移动操作加上 `noexcept`。

## C 与 C++ 写法对照

| 场景 | C 语言常见写法 | 现代 C++ 写法 | 核心优势 |
| :--- | :--- | :--- | :--- |
| 独占堆对象 | `Node* p = malloc(sizeof(Node)); ... free(p);` | `auto p = std::make_unique<Node>();` | 离开作用域自动释放，永不漏 `free` |
| 所有权转移 | `dst = src; src = NULL;` | `dst = std::move(src);` | 编译器强制禁止误拷贝，自动置空源指针 |
| 共享堆对象 | 手写结构体加 `int ref_cnt` 手动增减 | `auto p = std::make_shared<int>(v);` | 控制块自动维护计数，归零自动析构 |
| 树节点回指父节点 | `TreeNode* parent;`（父销毁后悬空） | `std::weak_ptr<TreeNode> parent;` + `lock()` | 打破循环引用，且可检测父节点是否存活 |
| 容器转移缓冲区 | `memcpy` 深拷贝或手写指针接管函数 | `Buffer(Buffer&&) noexcept` + `std::move` | $O(1)$ 零分配接管资源，与标准库无缝衔接 |

以“单链表头删”为例对比两种写法：

```c
/* C 写法：必须先暂存旧头指针，再手动 free */
void pop_front(Node** head) {
    if (*head == NULL) return;
    Node* old = *head;
    *head = old->next;
    free(old);
}
```

```cpp
// C++ 写法：转移所有权的同时，旧头节点自动析构释放
void popFront(std::unique_ptr<Node>& head) {
    if (!head) return;
    head = std::move(head->next);
}
```

## 常见错误与判题提示

1. **按值遍历 `std::vector<std::unique_ptr<T>>`**
   - 错误：`for (auto p : vec)` 会尝试拷贝 `unique_ptr`，直接编译报错。
   - 正确：使用引用 `for (const auto& p : vec)` 或通过下标访问 `vec[i]`。

2. **对 `unique_ptr` 调用 `std::move` 后继续解引用**
   - `std::move(p)` 将资源交出后，`p` 自动变为 `nullptr`，继续访问 `p->val` 会引发运行时段错误（RE）。

3. **用同一个裸指针构造多个 `shared_ptr`**
   - 错误：`int* raw = new int(1); shared_ptr<int> a(raw), b(raw);` 会创建两个互相独立的控制块，析构时发生 double free。
   - 正确：始终通过 `std::make_shared` 创建，再通过拷贝 `shared_ptr` 共享同一个控制块。

4. **把 `weak_ptr` 当作普通指针解引用，或忘记检查 `lock()` 返回值**
   - `weak_ptr` 不支持 `->` 和 `*`，必须先用 `auto p = wp.lock();` 获取临时 `shared_ptr`，判空后再访问。

5. **移动构造 / 移动赋值后忘记置空源对象**
   - 若移动后不把 `other.data_ = nullptr; other.size_ = 0;`，则 `other` 析构时会再次 `delete[]` 同一块内存，立刻被判题机的 `memcheck` 拦截为“同一块内存被 delete 了两次”。

6. **移动赋值忘记释放旧内存或忘记处理自移动赋值**
   - 接管新指针前必须先 `delete[] data_;`，否则当前缓冲区发生内存泄漏；
   - 必须先判断 `if (this == &other) return *this;`，防止 `a = std::move(a)` 把自己的缓冲区提前释放。

7. **忘记 `noexcept` 或在 `Buffer(0)` 中错误分配内存**
   - 移动构造与移动赋值不加 `noexcept` 会导致 `static_assert` 编译失败；
   - `Buffer(0)` 不应调用 `new int[0]`，而应直接置 `data_ = nullptr`，确保零堆分配。

8. **规范检查（forbid / require）提示**
   - 本章前四题禁止直接写 `new` / `delete`，并要求使用 `make_unique` / `make_shared` / `std::move` / `lock()`；注释中也尽量避免出现被禁用的关键字词，以免触发源码规范拦截。

## 本章题目与知识点对应

| 题号 | 题目 | 题型 | 核心知识点 | 内存检查 |
| :--- | :--- | :--- | :--- | :---: |
| `u01-unique-list` | unique_ptr 单链表 | 函数题 | `unique_ptr`、`make_unique`、`std::move` 反转链表、`get()` 非拥有遍历 | 是 |
| `u02-unique-transfer` | unique_ptr 任务所有权转移 | 完整程序 | `vector<unique_ptr<Task>>`、跨容器 `std::move`、`pop_back` 自动释放 | 否 |
| `u03-shared-count` | shared_ptr 引用计数模拟 | 完整程序 | `shared_ptr`、`make_shared`、拷贝与 `reset()` 对 `use_count()` 的影响 | 否 |
| `u04-weak-parent` | weak_ptr 树节点父指针 | 函数题 | `shared_ptr` + `weak_ptr` 打破循环引用、`parent.lock()` 向上回溯 | 是 |
| `u05-move-buffer` | 五法则动态缓冲区 Buffer | 函数题 | 五法则、深拷贝、零分配 `noexcept` 移动构造/赋值、自赋值与零泄漏验证 | 是 |

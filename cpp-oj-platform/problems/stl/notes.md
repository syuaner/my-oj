# STL 与模板入门

## 本章导读

如果说“类与继承”让你学会用面向对象的方式组织代码，那么 **STL（Standard Template Library，标准模板库）与模板**就是让 C++ 在工程开发与算法竞赛中如虎添翼的真正引擎。在 C 语言中，每换一种数据类型就要重新手写动态数组、链表、排序回调、哈希表或二叉堆；而在 C++ 中，标准库已经把最常用的容器与算法封装成了类型安全、零额外运行时开销的模板组件。

STL 建立在三大正交支柱之上：**容器（Containers）**负责存储数据，**算法（Algorithms）**负责处理数据，**迭代器（Iterators）**作为通用粘合剂把两者解耦。任何遵循迭代器约定的序列（包括 `std::vector`、`std::string`，甚至 C 语言的原生数组指针 `int*`）都可以直接复用 `std::sort`、`std::unique`、`std::binary_search` 等标准算法。

学完本章后，你将掌握：
- `std::vector` 配合 `sort + unique + erase` 去重与二分查找的标准惯用法；
- 使用 **Lambda 表达式**编写清晰高效的多关键字排序比较器，理解严格弱序；
- `std::map` 统计词频以及“转存 `vector` 按值排序”的经典模式；
- 自己动手编写**函数模板**（泛型迭代器算法）和**类模板**（泛型栈 + 标准异常处理）；
- 使用 `std::priority_queue` 声明小根堆解决经典贪心问题（合并果子）。

## 核心概念

### 1. `std::vector` 与排序去重三步曲

`std::vector<T>` 是连续内存的动态数组，支持 $O(1)$ 随机访问和均摊 $O(1)$ 尾部追加（`push_back`），离开作用域时自动释放底层堆内存，彻底告别手动 `malloc`/`realloc`/`free`。

对无序数组去重并做二分查询的经典写法如下：

```cpp
std::sort(a.begin(), a.end());
a.erase(std::unique(a.begin(), a.end()), a.end());
bool exists = std::binary_search(a.begin(), a.end(), x);
```

- `std::unique` 只把**相邻**重复元素前移覆盖，并返回一个指向逻辑末尾的迭代器，容器的 `size()` 并不会自动缩小，因此必须紧跟 `a.erase(new_end, a.end())`（Erase-Remove 惯用法）。
- 若不仅想知道是否存在，还想获取元素下标，可用 `auto it = std::lower_bound(a.begin(), a.end(), x);`，检查 `it != a.end() && *it == x`。

### 2. `std::sort` 与 Lambda 表达式

Lambda 表达式是 C++11 引入的匿名函数对象，基本语法为 `[捕获列表](参数列表) { 函数体 }`。直接作为 `std::sort` 的第三个参数传入，既省去给一次性比较函数起名的麻烦，又便于编译器内联优化：

```cpp
std::sort(stu.begin(), stu.end(), [](const Student& a, const Student& b) {
    if (a.total() != b.total()) return a.total() > b.total();
    if (a.math != b.math) return a.math > b.math;
    return a.name < b.name;
});
```

- **严格弱序（Strict Weak Ordering）**：比较器 `cmp(a, b)` 回答的是“`a` 是否严格排在 `b` 前面”。当 `a` 与 `b` 等价时必须返回 `false`——也就是说，条件末尾只能写 `<` 或 `>`，绝不能写 `<=` 或 `>=`。

### 3. `std::map` 关联容器与按值排序

`std::map<Key, Value>` 底层基于红黑树，所有键值对按 `Key` 自动升序维护，单次查找、插入、删除均为 $O(\log n)$。

```cpp
std::map<std::string, int> freq;
std::string word;
while (std::cin >> word) {
    ++freq[word];  // 若 word 不存在，自动插入并初始化为 0，再加 1
}

// map 只能按 key 排序；若要按 value（频次）排序，先转入 vector
std::vector<std::pair<std::string, int>> items(freq.begin(), freq.end());
std::sort(items.begin(), items.end(), [](const auto& a, const auto& b) {
    if (a.second != b.second) return a.second > b.second;
    return a.first < b.first;
});
```

### 4. 函数模板、类模板与迭代器区间 `[first, last)`

STL 约定所有算法都操作**左闭右开区间 `[first, last)`**：`first` 指向首元素，`last` 指向尾元素的**下一个位置**（尾后哨兵）。空区间表示为 `first == last`，原生数组 `a[0..n-1]` 的区间表示为 `[a, a + n)`。

```cpp
template <class It, class T>
It myFind(It first, It last, const T& val) {
    for (; first != last; ++first) {
        if (*first == val) return first;
    }
    return last;
}

template <class It>
void myReverse(It first, It last) {
    while (first != last) {
        --last;
        if (first == last) break;
        std::swap(*first, *last);
        ++first;
    }
}
```

- **类模板**：`template <class T> class Stack`，使用时显式指定类型参数（如 `Stack<int>`、`Stack<std::string>`），编译器在编译期分别生成强类型的专用代码。
- **异常处理**：遇到非法调用（如空栈执行 `pop()` 或 `top()`）时，通过 `throw std::out_of_range("empty stack");` 抛出标准异常；调用方用 `try { ... } catch (const std::out_of_range& e) { ... }` 捕获处理。

```cpp
template <class T>
class Stack {
    std::vector<T> data_;
public:
    void push(const T& x) { data_.push_back(x); }
    void pop() {
        if (data_.empty()) throw std::out_of_range("empty stack");
        data_.pop_back();
    }
    const T& top() const {
        if (data_.empty()) throw std::out_of_range("empty stack");
        return data_.back();
    }
    std::size_t size() const { return data_.size(); }
    bool empty() const { return data_.empty(); }
};
```

调用端统一捕获异常示例：

```cpp
Stack<int> st;
try {
    st.pop();
} catch (const std::out_of_range& e) {
    std::cout << "error\n";
}
```

### 5. `std::priority_queue` 优先队列与常用复杂度

`std::priority_queue` 是基于二叉堆的容器适配器，默认是**大根堆**（`top()` 返回最大值）。声明**小根堆**的固定模板写法如下：

```cpp
#include <functional>
#include <queue>
#include <vector>

std::priority_queue<long long, std::vector<long long>, std::greater<long long>> pq;
```

常用 STL 容器操作复杂度速查：

| 容器 | 核心操作 | 时间复杂度 | 底层结构 |
| --- | --- | --- | --- |
| `std::vector<T>` | 随机访问 `v[i]` / 尾插 `push_back` | $O(1)$ / 均摊 $O(1)$ | 连续动态数组 |
| `std::map<K, V>` | 查找 / 插入 / 删除 | $O(\log n)$ | 红黑树（按键有序） |
| `std::priority_queue<T>` | `top()` / `push()` / `pop()` | $O(1)$ / $O(\log n)$ / $O(\log n)$ | 二叉堆 |
| `std::sort` | 排序 $n$ 个元素 | $O(n \log n)$ | 内省排序（Introsort） |

## C 与 C++ 写法对照

| 需求场景 | C 语言常见写法 | C++ STL 与模板写法 |
| --- | --- | --- |
| 动态数组 | `malloc` + 手动维护 `cap`/`len` + `realloc` | `std::vector<int> a;` 自动扩容与释放 |
| 多关键字排序 | `qsort` + 外部 `int cmp(const void*, const void*)` | `std::sort(v.begin(), v.end(), [](const auto& a, const auto& b){ ... });` |
| 词频统计 | 手写哈希表或先 `qsort` 再线性扫描 | `std::map<std::string, int> freq; ++freq[w];` |
| 泛型算法/容器 | `void*` + `elem_size` + 宏展开 | `template <class It>` / `template <class T> class Stack` |
| 小根堆 | 手写数组堆与 `sift_up` / `sift_down` | `priority_queue<long long, vector<long long>, greater<long long>>` |

## 常见错误与判题提示

1. **`unique` 后忘记 `erase`**
   - 只调用 `std::unique(a.begin(), a.end())` 而不接 `a.erase(...)`，`a.size()` 不会变化，尾部仍残留未定义的重复元素。
2. **`sort` 比较器写成 `<=` 或 `>=`**
   - 违反严格弱序在大量重复元素的测试点上会直接触发 `std::sort` 越界访问导致 RE。务必保证相等时返回 `false`。
3. **只读查询 `map` 时误用 `operator[]`**
   - 如果键不存在，`m[key]` 会悄悄插入一条默认值为 `0` 的记录；若只想判断是否存在而不修改容器，请使用 `m.find(key) != m.end()` 或 `m.count(key)`。
4. **手写迭代器模板时依赖随机访问运算符 `<`**
   - 在 `t04` 中，反转区间应只依赖 `!=`、`++`、`--`（兼容双向迭代器），且必须正确处理空区间 `first == last`，不能一上来就盲目执行 `--last`。
5. **类模板只读方法漏写 `const`**
   - `t05` 的判题机会通过 `const Stack<T>&` 调用 `top()`、`size()`、`empty()`，漏写末尾的 `const` 会直接导致编译错误（CE）。
6. **`priority_queue` 默认大根堆与 `int` 溢出**
   - `t06` 合并果子必须使用小根堆（`std::greater<long long>`），且堆中元素与累加总代价都必须是 `long long`，同时注意 $n = 1$ 时无需合并、代价为 `0`。

## 本章题目与知识点对应

| 题号 | 题目名称 | 难度 | 核心知识点 | 特别要求 |
| --- | --- | --- | --- | --- |
| `t01-vector-basic` | vector 排序去重与二分查找 | 基础 | `vector`、`sort + unique + erase`、`binary_search` | 必须使用 `vector` |
| `t02-sort-lambda` | sort 与 Lambda 多关键字排序 | 基础 | `std::sort`、Lambda 表达式、多关键字严格弱序 | 必须使用 Lambda 比较器 |
| `t03-map-wordcount` | map 词频统计与 Top-K | 进阶 | `std::map<string, int>`、EOF 循环读取、按值排序 | 必须使用 `map` |
| `t04-iterator-template` | 手写泛型迭代器算法 | 进阶 | 函数模板、左闭右开区间、原生指针/vector/string 通用 | 禁止调用 `std::find`/`std::reverse` |
| `t05-class-template-stack` | 类模板 Stack 与异常处理 | 挑战 | 类模板 `Stack<T>`、`const` 成员函数、`std::out_of_range` | 空栈抛出标准异常 |
| `t06-priority-queue` | 优先队列与合并果子 | 进阶 | `std::priority_queue` 小根堆、贪心、`long long` | 必须使用 `priority_queue` |

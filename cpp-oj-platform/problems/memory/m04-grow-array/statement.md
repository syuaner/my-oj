## 题目描述

判题机已为你定义好简易动态数组结构体：

```cpp
struct IntVec {
    int* data = nullptr;
    int size = 0;
    int cap = 0;
};
```

请你使用 `new[]` 和 `delete[]` 实现它的四个操作函数：

- `void push(IntVec& v, int x)`：在末尾追加元素 `x`。当 `v.size == v.cap` 时需要**翻倍扩容**（容量变化规律 `0 -> 1 -> 2 -> 4 -> 8 -> ...`），拷贝原有元素后释放旧数组。
- `void popBack(IntVec& v)`：删除末尾元素；若 `v.size == 0` 则忽略。
- `int get(const IntVec& v, int idx)`：返回下标 `idx` 处的元素（保证 `0 <= idx < v.size`）。
- `void destroy(IntVec& v)`：释放 `v.data`，并将 `v.data = nullptr`、`v.size = 0`、`v.cap = 0`。

判题机将执行一系列操作，在大批量 `push` 后校验你的总 `new` 分配次数（不超过 $2 \lceil \log_2(\text{max\_size}) \rceil + 5$，防止每次仅加 1 扩容），并在最后调用 `destroy` 后检查是否存在**内存泄漏**。

## 输入格式

第一行一个正整数 $Q$，表示操作次数。

接下来 $Q$ 行，每行是一条指令：
- `PUSH x`：调用 `push(v, x)`；
- `POP`：调用 `popBack(v)`；
- `GET i`：输出 `get(v, i)`；
- `SIZE`：输出当前 `v.size`。

## 输出格式

对于每条 `GET` 和 `SIZE` 指令，输出一行一个整数。

（输入输出与最终 `destroy` 均由判题机完成，你只需实现上述四个函数。）

## 与 C 的区别

- C 语言扩容动态数组通常依赖 `realloc(data, newCap * sizeof(int))`，但 C++ 没有与 `new[]` 配套的 `renew[]` 运算符。
- C++ 中手动扩容必须走标准三步：**分配新块 `new T[newCap]` -> 拷贝旧元素 -> `delete[]` 释放旧块**，这正是 `std::vector` 底层扩容的基本原理。
- 使用引用参数 `IntVec& v` 和 `const IntVec& v` 可以直接操作原结构体，避免了 C 语言中处处写指针 `IntVec* v` 和 `v->size` 的繁琐。

## 题目描述

系统维护了 $m$ 个编号为 $0 \dots m-1$ 的槽位，每个槽位存放一个 `std::shared_ptr<int>`，初始全部为空（`nullptr`）。

请编写完整程序，依次处理 $q$ 条命令：

- `CREATE i v`：用 `std::make_shared<int>(v)` 创建一个新的共享整数对象并放入槽位 `i`（槽位 `i` 原先指向的对象引用计数减 1）；
- `COPY dst src`：执行 `slots[dst] = slots[src]`，让槽位 `dst` 与 `src` 共享同一对象（若 `src` 为空，则 `dst` 也变为空）；
- `RESET i`：执行 `slots[i].reset()`，释放槽位 `i` 的所有权；
- `COUNT i`：输出 `slots[i].use_count()`；
- `VAL i`：若 `slots[i]` 非空，输出 `*slots[i]`，否则输出 `NULL`。

## 输入格式

第一行两个正整数 $m, q$，分别表示槽位数量与命令条数。

接下来 $q$ 行，每行一条上述格式的命令。

## 输出格式

对每条 `COUNT i` 或 `VAL i` 命令输出一行对应结果。

## 与 C 的区别

- 在 C 语言中，如果多个模块共享同一块堆内存，必须手工维护引用计数结构并在每次赋值、覆盖、释放时小心增减，一旦某条分支漏减或提前 `free` 就会造成泄漏或悬空指针。
- 在 C++ 中，`std::shared_ptr<T>` 内置了控制块（control block），拷贝赋值自动增加引用计数，覆盖或 `reset()` 自动减少引用计数，当计数降为 0 时自动析构对象并释放内存。
- 推荐使用 `std::make_shared<T>(args...)` 而非 `std::shared_ptr<T>(new T(args...))`：前者只需一次堆分配即可同时分配对象与控制块，更高效也更异常安全。

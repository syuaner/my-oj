## 题目描述

STL 的核心威力在于“算法与容器分离”：同一个泛型算法只要通过**迭代器区间 `[first, last)`** 操作数据，就能无缝作用于原生数组指针、`std::vector`、`std::string` 等各种容器。

请你手写实现以下两个函数模板（禁止调用 `std::find` 和 `std::reverse`）：

1. `template <class It, class T> It myFind(It first, It last, const T& val)`
   - 在左闭右开区间 `[first, last)` 中从前往后查找第一个满足 `*it == val` 的位置并返回该迭代器；
   - 若不存在，返回 `last`。
2. `template <class It> void myReverse(It first, It last)`
   - 原地反转左闭右开区间 `[first, last)` 中的元素顺序（当 `first == last` 时什么也不做）。

判题机将依次用三种不同的迭代器类型调用你的模板：
- 原生指针 `int*`（对普通 `int` 数组）；
- `std::vector<int>::iterator`；
- `std::string::iterator`。

## 输入格式

共 5 行：
- 第 1 行：整数 $n_1$ 和目标值 $t_1$；
- 第 2 行：$n_1$ 个整数（存入原生数组 `int*`；若 $n_1 = 0$ 则该行为空或跳过）；
- 第 3 行：整数 $n_2$ 和目标值 $t_2$；
- 第 4 行：$n_2$ 个整数（存入 `std::vector<int>`）；
- 第 5 行：字符串 $s$（若为 `-` 表示空串）和待查找字符 $c$。

## 输出格式

共 6 行：
- 第 1 行：在原生数组中 `myFind` 查找到的下标（未找到输出 `-1`）；
- 第 2 行：对原生数组执行 `myReverse` 后的序列（空序列输出 `EMPTY`）；
- 第 3 行：在 `vector<int>` 中 `myFind` 查找到的下标（未找到输出 `-1`）；
- 第 4 行：对 `vector<int>` 执行 `myReverse` 后的序列（空序列输出 `EMPTY`）；
- 第 5 行：在 `string` 中 `myFind` 查找到的下标（未找到输出 `-1`）；
- 第 6 行：对 `string` 执行 `myReverse` 后的字符串（空串输出 `EMPTY`）。

（输入输出均由判题机完成，你只需实现 `myFind` 和 `myReverse`。）

## 与 C 的区别

- C 语言想写一个既能处理 `int[]` 又能处理 `char[]` 的通用查找/反转函数，只能传 `void* base, size_t count, size_t elem_size` 并在内部用 `memcmp`/`memcpy` 按字节搬运，完全失去类型安全，且无法直接支持链表或非连续容器。
- C++ 使用函数模板 + 迭代器抽象（左闭右开区间 `[first, last)`）：编译器在编译期为 `int*`、`vector<int>::iterator`、`string::iterator` 分别实例化出零开销的专用机器码，既类型安全又高度复用。

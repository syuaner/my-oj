## 题目描述

给定 $n$ 个整数和 $q$ 次查询。请你使用 `std::vector` 配合 `<algorithm>` 中的标准算法完成以下任务：

1. 将这 $n$ 个整数**升序排序并去重**（使用 `std::sort`、`std::unique` 和 `vector::erase`）；
2. 输出去重后的元素个数以及升序排列的去重序列；
3. 对于接下来的 $q$ 个查询值 $x$，利用二分查找（`std::binary_search` 或 `std::lower_bound`）判断 $x$ 是否出现在序列中，存在输出 `YES`，否则输出 `NO`。

## 输入格式

第一行两个正整数 $n, q$。

第二行 $n$ 个用空格分隔的整数 $a_1, a_2, \dots, a_n$。

第三行 $q$ 个用空格分隔的整数 $x_1, x_2, \dots, x_q$，表示每次查询的目标值。

## 输出格式

第一行一个整数 $m$，表示去重后的元素个数。

第二行 $m$ 个用空格分隔的整数，表示升序去重后的序列。

接下来 $q$ 行，第 $i$ 行输出 `YES` 或 `NO`，表示 $x_i$ 是否存在。

## 与 C 的区别

- C 语言中动态数组需要手动 `malloc`/`realloc`/`free`，排序需要写带 `void*` 强转的 `qsort` 比较函数，去重和二分查找也要手写循环，代码冗长且容易写错边界。
- C++ 使用 `std::vector<int>` 自动管理内存，配合 `std::sort` + `std::unique` + `erase` 三行即可完成排序去重，`std::binary_search` 一行即可完成类型安全的二分查找。
- 数据规模达到 $10^5$ 时，别忘了在 `main` 开头加上 `ios::sync_with_stdio(false); cin.tie(nullptr);` 并用 `'\n'` 代替 `endl`。

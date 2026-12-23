## 题目描述

请实现以下三个函数，准确掌握 `const` 修饰指针时的不同位置与语义：

1. `int sum(const int* begin, const int* end)`：
   计算半开区间 `[begin, end)` 内所有整数的和。若 `begin == end`，返回 `0`。
2. `void fill(int* const p, int n, int v)`：
   将指针 `p` 所指向的连续 `n` 个整数 `p[0..n-1]` 全部赋值为 `v`。注意 `p` 本身是 `const` 指针（不能自增修改 `p`）。
3. `const char* findChar(const char* s, char c)`：
   在以 `'\0'` 结尾的 C 风格字符串 `s` 中查找字符 `c` 首次出现的位置，返回指向该字符的 `const char*`；若未找到，返回 `nullptr`。

判题机会维护一个长度为 $n$ 的数组，并按指令调用上述三个函数。

## 输入格式

第一行两个正整数 $n, q$。

第二行 $n$ 个整数 $a_0, a_1, \dots, a_{n-1}$。

接下来 $q$ 行，每行一条指令：

- `SUM l r`：调用 `sum(a + l, a + r)` 并输出区间和（$0 \le l \le r \le n$）；
- `FILL l len v`：调用 `fill(a + l, len, v)`（$0 \le l, l + \text{len} \le n$）；
- `FIND str ch`：调用 `findChar(str.c_str(), ch)`，若返回 `nullptr` 输出 `-1`，否则输出该字符在 `str` 中的 0-based 下标。

## 输出格式

每遇到一条 `SUM` 或 `FIND` 指令输出一行对应的结果整数。

（输入输出均由判题机完成，你只需实现 `sum`、`fill` 和 `findChar`。）

## 与 C 的区别

- C 和 C++ 都采用「**从右向左读**」规则理解指针与 `const`：`const int* p` 是指向 `const int` 的指针（底层 `const`），`int* const p` 是指向 `int` 的常量指针（顶层 `const`）。
- C 语言的 `strchr(const char*, int)` 为了兼容历史代码返回了非 `const` 的 `char*`，破坏了常量安全性；C++ 重载了 `const char*` 版本，本题也要求 `findChar` 返回 `const char*`，避免通过返回值偷偷修改只读字符串。
- C++ 使用类型安全的 `nullptr` 替代 C 的宏 `NULL`。

## 题目描述

请实现一个支持链式调用的字符串拼接器 `StringBuilder`，提供以下公有成员函数：

- `StringBuilder& append(const std::string& s)`：将字符串 `s` 追加到当前缓冲区末尾，返回 `*this`；
- `StringBuilder& append(int x)`：将整数 `x` 的十进制表示追加到末尾，返回 `*this`；
- `std::string str() const`：返回当前拼接好的字符串；
- `void clear()`：清空当前缓冲区。

因为两个 `append` 重载都返回当前对象的引用 `StringBuilder&`，调用方可以写出 `sb.append("id=").append(42).append("!")` 这样的链式调用。

## 输入格式

第一行一个正整数 $Q$，表示操作次数。

接下来 $Q$ 行，每行是一条指令：
- `S token`：调用 `sb.append(token)`；
- `I x`：调用 `sb.append(x)`；
- `CHAIN s1 x s2`：执行链式调用 `sb.append(s1).append(x).append(s2)`；
- `SHOW`：输出 `[当前字符串]`（用方括号包裹以便区分空串）；
- `CLEAR`：调用 `sb.clear()`。

## 输出格式

对每条 `SHOW` 指令输出一行 `[当前字符串]`。

（输入输出均由判题机完成，你只需实现 `StringBuilder` 类。）

## 与 C 的区别

- C 语言要实现类似拼接器只能反复传指针调用：`sb_append_str(&sb, "id="); sb_append_int(&sb, 42);`，且因为没有函数重载，还必须给字符串版和整数版起不同的函数名。
- C++ 每个非静态成员函数内部都有一个隐式指针 `this` 指向当前对象，返回 `*this` 的引用（`StringBuilder&`）即可自然地连续点号调用。
- **切记返回类型必须带 `&`**：如果写成按值返回 `StringBuilder`，链式调用的后半段会修改临时副本，导致原对象漏掉后续追加的内容。

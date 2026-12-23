## 题目描述

本章的综合挑战：请你仅使用原始 `char*`、`new[]` / `delete[]` 和 `<cstring>`，从零实现一个迷你版的 `MyString` 类，完整支持三法则与常用运算符：

- `MyString()`：默认构造为空串 `""`；
- `MyString(const char* s)`：从 C 字符串构造（若 `s == nullptr` 则视为空串）；
- `MyString(const MyString& other)`：深拷贝构造函数；
- `MyString& operator=(const MyString& other)`：深拷贝赋值运算符（必须安全处理自赋值 `a = a`）；
- `~MyString()`：析构函数，释放内部缓冲区；
- `std::size_t size() const`：返回字符串长度（不含结尾 `'\0'`）；
- `const char* c_str() const`：返回以 `'\0'` 结尾的只读 C 字符串指针；
- `char& operator[](std::size_t i)` 与 `const char& operator[](std::size_t i) const`：下标访问；
- `MyString operator+(const MyString& rhs) const`：拼接两个 `MyString` 并返回新对象；
- `bool operator==(const MyString& rhs) const`：比较两个字符串内容是否完全相等；
- `friend std::ostream& operator<<(std::ostream& os, const MyString& s)`：将字符串内容输出到流。

判题机将维护编号为 `0..7` 的 8 个 `MyString` 槽位，全面测试空串、构造、深拷贝、自赋值、拼接、下标修改、相等比较和流输出，并在最后检查是否存在**内存泄漏**或**重复释放**。

## 输入格式

第一行一个正整数 $Q$，表示操作次数。

接下来 $Q$ 行，每行是一条指令（槽位编号均在 `0..7` 范围内）：
- `DEF id`：在槽位 `id` 默认构造空串；
- `SET id text`：用 `const char*` 构造槽位 `id`（若 `text` 为 `-` 表示空串 `""`）；
- `COPY dst src`：拷贝构造槽位 `dst` 为槽位 `src` 的副本；
- `ASSIGN dst src`：执行 `*slots[dst] = *slots[src]`（`dst == src` 即自赋值）；
- `ADD dst a b`：执行 `*slots[dst] = *slots[a] + *slots[b]`；
- `MOD id idx ch`：将槽位 `id` 下标 `idx` 的字符改为 `ch`；
- `EQ a b`：输出 `*slots[a] == *slots[b]`（`1` 或 `0`）；
- `SHOW id`：输出 `<size> [<内容>]`（通过 `size()`、`c_str()` 与 `operator<<` 校验）。

## 输出格式

对于每条 `EQ` 和 `SHOW` 指令输出一行结果。

（输入输出与最终槽位释放均由判题机完成，你只需实现 `MyString` 类。）

## 与 C 的区别

- C 语言操作字符串总是伴随着手动 `strlen`、`malloc(len + 1)`、`strcpy`、`strcat` 和 `free`，一不小心就会缓冲区溢出或忘记释放。
- 通过把 `char*` 封装进 `MyString` 类，并实现三法则和 `+`、`==`、`[]`、`<<` 运算符，调用方可以像写数学公式一样安全地写 `c = a + b;`——这正是标准库 `std::string` 的设计精髓。

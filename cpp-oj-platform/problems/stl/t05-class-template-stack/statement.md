## 题目描述

请实现一个泛型栈类模板 `template <class T> class Stack`（内部推荐使用 `std::vector<T>` 存储元素），对外提供以下公有成员函数：

- `void push(const T& x)`：将元素 `x` 压入栈顶；
- `void pop()`：弹出栈顶元素；若栈为空，抛出 `std::out_of_range("empty stack")`；
- `const T& top() const`：返回栈顶元素的常引用；若栈为空，抛出 `std::out_of_range("empty stack")`；
- `std::size_t size() const`：返回栈中元素个数；
- `bool empty() const`：返回栈是否为空。

判题机会分别实例化 `Stack<int>` 和 `Stack<std::string>`，按输入命令依次调用上述接口，并在调用 `pop()` 和 `top()` 时捕获 `std::out_of_range` 异常输出 `error`。

## 输入格式

输入分为两段，第一段测试 `Stack<int>`，第二段测试 `Stack<std::string>`：

- 第一段首行一个正整数 $q_1$，接下来 $q_1$ 行每行一条指令：
  - `PUSH x`（压入整数 $x$）
  - `POP`
  - `TOP`
  - `SIZE`
  - `EMPTY`
- 第二段首行一个正整数 $q_2$，接下来 $q_2$ 行格式同上（其中 `PUSH s` 压入不含空白的字符串 $s$）。

## 输出格式

对每条有输出的指令输出一行：
- `TOP`：若栈非空输出栈顶元素；若捕获到 `std::out_of_range` 输出 `error`；
- `POP`：若栈非空无输出；若捕获到 `std::out_of_range` 输出 `error`；
- `SIZE`：输出当前元素个数；
- `EMPTY`：栈空输出 `true`，非空输出 `false`。

（指令解析、异常捕获与输出均由判题机完成，你只需实现类模板 `Stack<T>`。）

## 与 C 的区别

- C 语言要同时支持“整型栈”和“字符串栈”，要么把代码复制粘贴改名成 `IntStack` / `StrStack`，要么用 `void*` 失去编译期类型检查；遇到空栈出栈时只能返回错误码或直接 `abort()`。
- C++ 使用**类模板** `template <class T> class Stack`，只需写一份代码就能为 `int`、`std::string` 乃至任意自定义类型生成强类型的专用栈。
- C++ 使用**异常机制（`throw` / `try` / `catch`）**把正常返回值与错误处理彻底分离：`top()` 可以干净地返回 `const T&`，遇到非法访问时抛出标准异常 `std::out_of_range` 交由调用方处理。

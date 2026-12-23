## 题目描述

请实现三个类 `Base`、`Member` 和 `Derived`（其中 `Derived` 公有继承自 `Base`，并且包含一个 `Member` 类型的成员变量），观察并验证 C++ 中继承与组合同时存在时的**构造顺序**与**析构顺序**：

- `Base`：
  - 构造函数向 `std::cout` 输出 `Base ctor\n`
  - **虚析构函数**向 `std::cout` 输出 `Base dtor\n`
- `Member`：
  - 构造函数向 `std::cout` 输出 `Member ctor\n`
  - 析构函数向 `std::cout` 输出 `Member dtor\n`
- `Derived : public Base`（包含一个 `Member` 成员）：
  - 构造函数向 `std::cout` 输出 `Derived ctor\n`
  - 析构函数向 `std::cout` 输出 `Derived dtor\n`

判题机会根据输入命令，分别在栈上构造 `Derived` / `Base` 对象，以及通过 `Base* p = new Derived(); ... delete p;` 在堆上以基类指针管理 `Derived` 对象，检查构造和析构日志是否完全符合预期。

## 输入格式

第一行一个正整数 $q$，表示操作次数。

接下来 $q$ 行，每行一条命令：
- `STACK`：在一个局部作用域中创建栈对象 `Derived d;` 并立即离开作用域；
- `HEAP`：执行 `Base* p = new Derived(); delete p;`；
- `BASE`：在一个局部作用域中创建栈对象 `Base b;` 并立即离开作用域；
- `BATCH k`：连续 `new Derived()` $k$ 次存入 `Base*` 数组，随后按顺序全部 `delete`。

## 输出格式

按照每次构造与析构的先后顺序逐行输出对应日志（严格逐字节比对）。

（命令读取与对象创建销毁由判题机完成，你只需定义 `Base`、`Member`、`Derived`。）

## 与 C 的区别

- C 语言结构体没有构造函数和析构函数，嵌套结构体和“伪继承”的初始化、清理顺序完全依赖程序员手动调用 `init_xxx()` 与 `destroy_xxx()`，顺序颠倒极易引发悬空指针或资源泄漏。
- C++ 由编译器严格保证构造顺序：**先构造基类子对象 → 再按声明顺序构造成员对象 → 最后执行派生类构造函数体**；析构顺序则严格相反。
- 如果 `Base` 的析构函数不是 `virtual`，执行 `Base* p = new Derived(); delete p;` 时不会触发 `~Derived()` 和 `~Member()`，导致日志缺失与未定义行为。

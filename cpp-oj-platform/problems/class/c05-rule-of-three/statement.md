## 题目描述

当一个类内部直接管理堆内存（`int*`）时，编译器自动生成的默认拷贝只做**浅拷贝**（仅仅复制指针地址），会导致两个对象指向同一块内存，不仅修改互相干扰，析构时还会触发**二次释放（Double Free）**。

请你遵循**三法则（Rule of Three）**实现 `IntArray` 类，提供以下公有接口：

- `explicit IntArray(int n = 0)`：分配长度为 `n` 的整型数组并将所有元素初始化为 `0`；
- `IntArray(const IntArray& other)`：拷贝构造函数，执行深拷贝；
- `IntArray& operator=(const IntArray& other)`：拷贝赋值运算符，安全处理自赋值 `a = a`，释放旧内存并执行深拷贝；
- `~IntArray()`：析构函数，释放动态数组；
- `int size() const`：返回数组长度；
- `int& at(int i)` 与 `const int& at(int i) const`：返回下标 `i` 处元素的引用。

判题机将维护编号为 `0..7` 的 8 个对象槽位，测试构造、拷贝构造、修改原数组后验证副本不受影响、自赋值 `a = a` 以及程序结束时是否存在**内存泄漏**或**重复释放**。

## 输入格式

第一行一个正整数 $Q$，表示操作次数。

接下来 $Q$ 行，每行是一条指令（`id, dst, src` 均在 `0..7` 范围内）：
- `MAKE id n`：在槽位 `id` 创建 `IntArray(n)`；
- `COPY dst src`：用拷贝构造将槽位 `src` 复制到槽位 `dst`；
- `ASSIGN dst src`：执行 `*slots[dst] = *slots[src]`（当 `dst == src` 时即自赋值）；
- `SET id idx val`：将槽位 `id` 下标 `idx` 的元素设为 `val`；
- `GET id idx`：通过 `const IntArray&` 输出槽位 `id` 下标 `idx` 的元素；
- `SIZE id`：输出槽位 `id` 的长度；
- `DUMP id`：输出槽位 `id` 的全部元素（空格分隔，长度为 0 时输出 `EMPTY`）。

## 输出格式

对于每条 `GET`、`SIZE` 和 `DUMP` 指令输出一行结果。

（输入输出与最终槽位销毁均由判题机完成，你只需实现 `IntArray` 类。）

## 与 C 的区别

- C 语言对包含堆指针的结构体执行 `b = a;` 永远只是按字节浅拷贝，必须手写 `int_array_clone` 和 `int_array_destroy` 并靠程序员人工调用。
- C++ 通过**拷贝构造函数**、**拷贝赋值运算符**和**析构函数**（合称**三法则**）接管对象的复制与销毁，让自定义资源类像内置类型一样安全地赋值、传参和离开作用域自动清理。
- 拷贝赋值运算符中必须防范自赋值（`if (this == &other) return *this;`）或采用 copy-and-swap 惯用法，否则 `a = a` 时释放旧内存会直接摧毁自身数据。

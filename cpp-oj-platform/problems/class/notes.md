# 第四章：类与对象

## 本章导读

在前三章中，我们完成了从 C 的 `stdio`、指针和 `malloc` 向 C++ 的 `iostream`、引用和 `new/delete` 的平稳过渡。从本章**类与对象（`class`）**开始，你将正式掌握 C++ 最核心的抽象能力：把**数据成员、不变式约束、对外操作接口以及资源的自动申请与释放**封装进同一个类型中。

在 C 语言里，结构体只是字段的打包，外部代码随时可以破坏内部状态，程序退出前也必须靠人肉记住调用 `destroy`。而在 C++ 中，构造函数确保对象“出生即合法”，析构函数确保对象“离开作用域自动善后”，三法则与运算符重载则让自定义类型用起来像内置类型一样自然安全。本章 8 道题将带你从最简单的 `Rectangle` 一路进阶到完整手写 `MyString`。

## 核心概念

### 1. 封装与访问控制（`public` / `private`）

- `class` 默认访问权限为 `private`，`struct` 默认为 `public`；除此之外二者在语法上完全一致。
- 工程惯例：仅用于聚合公开字段的简单数据结构（如链表 `Node`）用 `struct`；需要隐藏内部实现、维护数据不变式的对象用 `class`。
- 将成员变量设为 `private` 后，所有修改都必须经过公有成员函数，从而保证对象状态永远合法（例如 `Fraction` 永远分母为正且最简）。

### 2. 构造函数、成员初始化列表与默认参数

构造函数与类同名、无返回值，在对象创建时自动调用。推荐优先使用**成员初始化列表**初始化成员：

```cpp
class Fraction {
public:
    Fraction(long long num = 0, long long den = 1) : num_(num), den_(den) {
        normalize();  // 保证类不变式：分母为正、0 表示为 0/1、约分最简
    }

private:
    long long num_;
    long long den_;
};
```

- **初始化列表 vs 函数体赋值**：写在构造函数体里的 `num_ = num;` 实质是“先默认初始化，再执行赋值”；对于 `const` 成员、引用成员或无默认构造函数的成员对象，只能写在初始化列表中。
- **初始化顺序陷阱**：成员变量始终按照**类定义中的声明顺序**初始化，与初始化列表里的书写顺序无关。
- **单参构造函数与 `explicit`**：如 `explicit IntArray(int n = 0)` 加上 `explicit` 可防止意外的隐式类型转换（如把整数 `5` 误传给需要 `IntArray` 的函数）。

### 3. `const` 成员函数与 `this` 指针链式调用

每个非静态成员函数内部都有一个隐式指针 `this` 指向当前对象：

- **只读接口必须加 `const`**：在函数声明末尾写 `const`（如 `double area() const`、`int size() const`），意味着 `this` 的类型变为 `const T*`。如果漏掉 `const`，该函数将无法在 `const Rectangle` 或 `const IntArray&` 上被调用。
- **成对提供 `const` 与非 `const` 重载**：例如下标访问函数通常写两份：
  ```cpp
  int& at(int i) { return data_[i]; }               // 可读可写
  const int& at(int i) const { return data_[i]; }   // 供 const 对象只读访问
  ```
- **返回 `*this` 实现链式调用**：
  ```cpp
  StringBuilder& append(const std::string& s) {
      buf_ += s;
      return *this;  // 返回当前对象自身的引用
  }
  ```
  切记返回类型必须是 `StringBuilder&`；若误写成按值返回 `StringBuilder`，链式调用的后续步骤只会修改临时副本，原对象不受影响。

### 4. `static` 静态成员与对象生命周期追踪

- `static` 成员变量不属于某个具体对象，而是由**整个类共享一份**。C++17 起支持在类内直接写 `inline static int alive_ = 0;`，省去类外重复定义。
- `static` 成员函数没有 `this` 指针，只能访问静态成员，通过 `Widget::alive()` 调用。
- 追踪对象总数时，不仅默认构造函数要递增计数，**拷贝构造函数 `Widget(const Widget&)`** 也必须递增计数，否则拷贝产生的对象在析构时会多减一次，导致计数失衡。

### 5. RAII、三法则（Rule of Three）与 `= delete`

**RAII（Resource Acquisition Is Initialization）** 是 C++ 最重要的编程范式：在构造函数中获取资源，在析构函数中释放资源。只要对象离开作用域（哪怕中途 `return`），析构函数都会自动执行，彻底杜绝资源泄漏。

如果一个类内部直接持有裸指针（如 `int* data_`、`char* data_`），编译器自动生成的默认拷贝只是**浅拷贝**（复制指针地址），会导致两个对象共享同一块堆内存，析构时必然触发**二次释放**。此时必须遵循**三法则**：

1. **析构函数 `~T()`**：释放内部动态内存；
2. **拷贝构造函数 `T(const T& other)`**：分配新内存并深拷贝内容；
3. **拷贝赋值运算符 `T& operator=(const T& other)`**：必须先检查**自赋值** `if (this == &other) return *this;`，且建议“先分配新内存、再释放旧内存”以保证异常安全：

```cpp
IntArray& operator=(const IntArray& other) {
    if (this == &other) return *this;
    int* nd = other.n_ > 0 ? new int[other.n_] : nullptr;
    for (int i = 0; i < other.n_; ++i) nd[i] = other.data_[i];
    delete[] data_;
    data_ = nd;
    n_ = other.n_;
    return *this;
}
```

对于本来就不应该被复制的资源类（例如链式栈 `Stack`），可以直接使用 C++11 的 **`= delete`** 在编译期禁用拷贝：

```cpp
Stack(const Stack&) = delete;
Stack& operator=(const Stack&) = delete;
```

### 6. 运算符重载与友元流操作

运算符重载让自定义类型无缝融入 C++ 语法生态：

- **成员运算符**：`operator+`、`operator-`、`operator*`、`operator/`、`operator==`、`operator<`、`operator[]`。不修改当前对象的二元运算符应加上 `const`。
- **友元非成员运算符**：`operator<<` 和 `operator>>` 的左操作数是 `std::ostream&` / `std::istream&`，不能作为 `Fraction` 或 `MyString` 的成员函数，必须声明为 `friend` 非成员函数，并返回流引用以支持 `cout << a << ' ' << b` 链式操作：

```cpp
friend std::ostream& operator<<(std::ostream& os, const Fraction& f) {
    return os << f.num_ << '/' << f.den_;
}
friend std::istream& operator>>(std::istream& is, Fraction& f) {
    long long a = 0, b = 1;
    char slash = 0;
    if (is >> a >> slash >> b) f = Fraction(a, b);
    return is;
}
```

## C 与 C++ 写法对照

| 场景 | C 语言写法 | C++ 写法 | 核心优势 |
| :--- | :--- | :--- | :--- |
| 数据与行为绑定 | `struct Rect` + 全局函数 `rect_area(&r)` | `class Rectangle` + 成员函数 `r.area()` | 数据隐藏、接口内聚、不污染全局命名 |
| 对象初始化 | 手动调用 `rect_init(&r, 3, 4)` | 构造函数 `Rectangle r(3, 4);` | 诞生即合法，杜绝未初始化字段 |
| 资源回收 | 退出前人工调用 `stack_destroy(&st)` | 析构函数 `~Stack()` 自动调用 | RAII 自动善后，提前返回也不泄漏 |
| 深拷贝语义 | `b = a` 永远是浅拷贝，需手写 `clone` | 拷贝构造 + 拷贝赋值运算符 | 赋值语法自然，彻底避免悬垂与二次释放 |
| 禁止复制 | 无法在编译期阻止结构体赋值 | `T(const T&) = delete;` | 把运行期崩溃提前变成编译期错误 |
| 类级共享计数 | 文件作用域全局 `static int g_cnt` | 类内 `inline static int alive_ = 0;` | 作用域清晰，随构造/析构自动维护 |
| 自定义运算 | `frac_add(a, frac_mul(b, c))` | `a + b * c`、`cin >> f`、`cout << f` | 数学表达式直观，无缝对接标准流 |

## 常见错误与判题提示

1. **只读成员函数漏写 `const`**
   - 判题机常通过 `const T& cr = obj; cr.area();` 测试接口，漏写 `const` 会直接导致编译错误（CE）。
2. **链式调用按值返回**
   - `StringBuilder append(...)` 漏掉引用符号 `&`，导致 `sb.append(a).append(b)` 丢失后半段内容。
3. **拷贝构造忘记维护静态计数**
   - 在 `c04-static-counter` 中，漏写 `Widget(const Widget&)` 会使编译器生成默认拷贝构造，导致拷贝出的对象不增加 `alive_` 却在析构时减 1。
4. **拷贝赋值未处理自赋值 `a = a`**
   - 错误 vs 正确对照：
     ```cpp
     // 错误：当 this == &other 时，先 delete[] data_ 会直接销毁自身数据！
     delete[] data_;
     data_ = new char[other.len_ + 1];

     // 正确：先判自赋值，再分配新缓冲区并拷贝，最后 delete[] 旧缓冲区
     if (this == &other) return *this;
     char* nd = new char[other.len_ + 1];
     std::memcpy(nd, other.data_, other.len_ + 1);
     delete[] data_;
     data_ = nd;
     ```
5. **`MyString()` 默认构造把 `data_` 置为 `nullptr`**
   - 空串应分配 `new char[1]{'\0'}`，确保 `c_str()`、`std::strlen`、`std::strcmp` 与 `operator<<` 永远安全可用。
6. **以为写了析构函数就会自动禁止拷贝**
   - 在 `c07-linked-stack` 中，自定义 `~Stack()` 后编译器仍会隐式生成浅拷贝构造与赋值，必须显式写出 `= delete` 才能通过 `static_assert` 检查。
7. **提交前的类设计自查清单**
   - 所有只读成员函数（`area`、`perimeter`、`str`、`size`、`top`、`empty`、`c_str`、`operator==`、`operator<`、`operator+`）末尾是否都加了 `const`？
   - 返回 `*this` 的成员函数（`append`、`operator=`）返回类型是否带了 `&`？
   - 管理堆内存的类是否同时处理了析构、拷贝构造与拷贝赋值（或用 `= delete` 显式禁用）？
   - `operator=` 是否能正确应对自赋值 `a = a`，且返回 `*this`？
   - 流运算符 `operator<<` 与 `operator>>` 是否声明为 `friend` 非成员函数，并返回对应的流引用？

### 进阶技巧：Copy-and-Swap 惯用法

除了手写 `if (this == &other)`，现代 C++ 还常用 **Copy-and-Swap** 复用拷贝构造函数和析构函数来实现异常安全的拷贝赋值：

```cpp
void swap(MyString& other) noexcept {
    std::swap(data_, other.data_);
    std::swap(len_, other.len_);
}

MyString& operator=(MyString copy) {  // 参数按值传递，自动调用拷贝构造
    swap(copy);                       // 与临时副本交换指针与长度
    return *this;                     // 离开函数时 copy 析构，自动释放旧内存
}
```

它天然免疫自赋值、代码零重复，且具备强异常安全性——在理解传统写法之后，推荐在实战中尝试这种更优雅的写法。

## 本章题目与知识点对应

| 题号 | 题目名称 | 难度 | 核心知识点 |
| :--- | :--- | :--- | :--- |
| `c01-rectangle` | 矩形类与封装 | 入门 | `class` 封装、`private`/`public`、构造函数、`const` 成员函数 |
| `c02-fraction-init` | 分数类与初始化列表 | 基础 | 成员初始化列表、默认参数、类不变式（约分与正分母） |
| `c03-this-chain` | `this` 指针与链式调用 | 基础 | `return *this` 引用返回、成员函数重载 |
| `c04-static-counter` | `static` 对象生命周期计数器 | 进阶 | `inline static` 成员、拷贝构造与析构计数、作用域生命周期 |
| `c05-rule-of-three` | 三法则：深拷贝动态数组 | 挑战 | 析构/拷贝构造/拷贝赋值、深拷贝、自赋值安全、`const` 重载 |
| `c06-operator-overload` | 分数类的运算符重载 | 进阶 | `+ - * / == <` 重载、友元流运算符 `<<` 与 `>>` |
| `c07-linked-stack` | 链式栈与禁止拷贝 | 进阶 | 内部嵌套结构体、RAII 析构释放链表、`= delete` 禁止拷贝 |
| `c08-mystring` | 手写 `MyString` 类 | 综合 | 完整三法则 + `[]`/`+`/`==`/`<<` 综合实战、零内存泄漏 |

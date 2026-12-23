## 题目描述

请定义抽象基类 `Shape` 及其三个派生类 `Circle`、`Rect`、`Triangle`，体验 C++ 通过**基类指针与虚函数**实现运行时多态：

- 基类 `Shape`：
  - 声明虚析构函数 `virtual ~Shape() = default;`
  - 声明纯虚函数 `virtual double area() const = 0;`
  - 声明纯虚函数 `virtual std::string name() const = 0;`
- 派生类 `Circle`：构造函数 `Circle(double r)`，`name()` 返回 `"Circle"`，`area()` 返回 $\pi r^2$（$\pi$ 取 `3.14159265358979323846`）。
- 派生类 `Rect`：构造函数 `Rect(double w, double h)`，`name()` 返回 `"Rect"`，`area()` 返回 $w \times h$。
- 派生类 `Triangle`：构造函数 `Triangle(double a, double b, double c)`，`name()` 返回 `"Triangle"`，`area()` 使用海伦公式计算：
  $$s = \frac{a+b+c}{2}, \quad \text{area} = \sqrt{s(s-a)(s-b)(s-c)}$$

判题机会把所有图形统一存放在 `Shape*` 数组中，依次调用 `name()` 和 `area()` 并累加总面积，最后通过 `delete` 逐个释放。

## 输入格式

第一行一个正整数 $n$，表示图形数量。

接下来 $n$ 行，每行描述一个图形：
- `C r`：半径为 $r$ 的圆；
- `R w h`：宽为 $w$、高为 $h$ 的矩形；
- `T a b c`：三边长为 $a, b, c$ 的三角形。

## 输出格式

前 $n$ 行，每行输出一个图形的 `name()` 与 `area()`，空格分隔。

第 $n + 1$ 行输出所有图形的面积总和。

（输入输出与内存释放均由判题机完成，你只需定义上述 4 个类。）

## 与 C 的区别

- C 语言要统一管理不同图形，通常要定义一个带 `enum type` 标签的结构体加 `union`，并在每个函数里写冗长的 `switch (s->type)` 分支，每新增一种图形都要修改所有 `switch`。
- C++ 使用继承与虚函数（动态绑定）：调用 `Shape* p` 的 `p->area()` 时，程序会在运行时通过虚函数表（vtable）自动派发到实际派生类的实现，新增图形时无需改动原有调用代码。
- 通过基类指针 `delete` 派生类对象时，基类必须声明 `virtual` 析构函数，否则只会调用基类析构函数，造成未定义行为。

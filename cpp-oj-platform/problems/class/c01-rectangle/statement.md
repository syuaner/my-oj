## 题目描述

请实现一个表示矩形的类 `Rectangle`，将宽 `w` 和高 `h` 封装为 `private` 成员变量，并提供以下公有接口：

- `Rectangle(double w, double h)`：构造函数，初始化矩形的宽和高；
- `double area() const`：返回矩形的面积 $w \times h$；
- `double perimeter() const`：返回矩形的周长 $2(w + h)$；
- `void scale(double factor)`：将矩形的宽和高同时乘以缩放因子 `factor`。

判题机会同时在 `const Rectangle` 和普通 `Rectangle` 对象上调用 `area()` 与 `perimeter()`，并验证 `scale(factor)` 后的结果。

## 输入格式

第一行一个正整数 $T$，表示测试组数。

接下来 $T$ 行，每行三个正实数 `w h factor`。

## 输出格式

共 $T$ 行，每行四个实数（绝对或相对误差不超过 $10^{-6}$）：依次为缩放前的面积、缩放前的周长、缩放后的面积、缩放后的周长。

（输入输出均由判题机完成，你只需实现 `Rectangle` 类。）

## 与 C 的区别

- C 语言中通常用 `struct Rectangle { double w, h; };` 配合一组散落的全局函数 `rect_area(const struct Rectangle* r)`、`rect_scale(struct Rectangle* r, double f)`，外部代码可以随意篡改结构体字段。
- C++ 使用 `class` 将数据与操作封装在一起，通过 `private` 隐藏内部状态，用构造函数确保对象创建时即处于合法状态。
- C++ 的 `const` 成员函数（如 `double area() const`）向编译器承诺不会修改对象成员，从而允许在 `const` 对象或 `const Rectangle&` 引用上安全调用。

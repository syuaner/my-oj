## 题目描述

请在指定的**命名空间**中实现以下三个函数：

1. `circle::area(double r)`：返回半径为 $r$ 的圆的面积 $\pi r^2$，其中 $\pi = 3.14159265358979323846$；
2. `square::area(double a)`：返回边长为 $a$ 的正方形的面积 $a^2$；
3. `geo::util::clamp(double x, double lo, double hi)`：将 $x$ 限制在区间 $[\text{lo}, \text{hi}]$ 内——若 $x < \text{lo}$ 返回 $\text{lo}$，若 $x > \text{hi}$ 返回 $\text{hi}$，否则返回 $x$。

判题机会分别通过 `circle::area`、`square::area` 和 `geo::util::clamp` 调用你的实现，并在编译期验证命名空间与函数签名。

## 输入格式

第一行一个正整数 $q$，表示查询次数。

接下来 $q$ 行，每行一条指令：

- `C r`：计算 `circle::area(r)`；
- `S a`：计算 `square::area(a)`；
- `L x lo hi`：计算 `geo::util::clamp(x, lo, hi)`。

## 输出格式

共输出 $q$ 行，每行一个浮点数（绝对或相对误差不超过 $10^{-6}$ 即视为正确）。

（输入输出均由判题机完成，你只需在对应命名空间内实现这三个函数。）

## 与 C 的区别

- C 语言所有全局函数共享同一个全局符号空间，为了避免命名冲突，只能靠手动加前缀（例如 `circle_area`、`square_area`）。
- C++ 提供 `namespace` 关键字将符号分组隔离，不同命名空间中可以定义同名函数、变量或类型，调用时用作用域解析运算符 `::` 精确定位。
- 命名空间支持多层嵌套（如 `geo::util`），C++17 起可以直接写成 `namespace geo::util { ... }`。
- 在头文件和工程代码中，应避免在全局作用域写 `using namespace std;`，以防重新引入命名冲突。

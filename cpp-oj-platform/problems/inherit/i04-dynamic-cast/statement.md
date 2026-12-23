## 题目描述

判题机已经预先定义了基类 `Shape` 以及派生类 `Circle`（含公开半径 `double r`）和 `Rect`（含公开宽高 `double w, h`），详见右侧接口区。

请你使用 `dynamic_cast<Circle*>` 实现以下两个函数：

1. `int countCircles(Shape** arr, int n)`：统计指针数组 `arr[0..n-1]` 中实际指向 `Circle` 对象的元素个数；
2. `void growCircles(Shape** arr, int n, double d)`：将数组 `arr[0..n-1]` 中所有实际为 `Circle` 对象的半径 `r` 增加 `d`（矩形与 `nullptr` 元素保持不变）。

判题机会先输出 `countCircles(arr, n)` 的结果，再调用 `growCircles(arr, n, d)`，最后依次输出所有非空图形更新后的面积以及总面积。

## 输入格式

第一行一个整数 $n$ 和一个实数 $d$。

接下来 $n$ 行，每行描述数组中的一个元素：
- `C r`：半径为 $r$ 的 `Circle`；
- `R w h`：宽为 $w$、高为 $h$ 的 `Rect`；
- `N`：空指针 `nullptr`。

## 输出格式

第一行一个整数，表示圆形个数。

接下来若干行，依次输出每个非空图形在半径增长后的面积（每行一个实数）。

最后一行输出所有非空图形的面积总和。

（输入输出与内存释放均由判题机完成，你只需实现 `countCircles` 和 `growCircles`。）

## 与 C 的区别

- C 语言的指针强制类型转换 `(Circle*)ptr` 在运行时不做任何类型检查：如果把一个 `Rect*` 错转成 `Circle*` 并修改 `c->r`，会直接破坏内存导致未定义行为。
- C++ 的 `dynamic_cast<Circle*>(ptr)` 会利用虚函数表中的运行时类型信息（RTTI）做安全检查：只有当 `ptr` 实际指向 `Circle`（或其子类）时才返回有效指针，否则返回 `nullptr`（对 `nullptr` 转型也安全返回 `nullptr`）。
- 注意：`dynamic_cast` 要求基类必须至少包含一个虚函数（多态类型），否则无法通过编译。

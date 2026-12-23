## 题目描述

请实现以下两个带有**默认参数**的函数：

1. `long long power(long long base, int exp = 2)`：
   计算整数幂 $\text{base}^{\text{exp}}$（$\text{exp} \ge 0$，约定 $\text{base}^0 = 1$）。不传 `exp` 时默认计算平方。
2. `std::string repeat(const std::string& s, int times = 2, const std::string& sep = "")`：
   将字符串 `s` 重复 `times` 次，相邻两次之间用 `sep` 分隔。若 `times <= 0`，返回空串 `""`。不传 `times` 时默认重复 2 次，不传 `sep` 时默认无分隔符。

判题机会分别用 1 个、2 个、3 个实参调用这两个函数，以验证默认参数是否生效。

## 输入格式

第一行一个正整数 $q$，表示调用次数。

接下来 $q$ 行，每行一条命令：

- `P1 base`：调用 `power(base)`；
- `P2 base exp`：调用 `power(base, exp)`；
- `R1 s`：调用 `repeat(s)`；
- `R2 s times`：调用 `repeat(s, times)`；
- `R3 s times sep`：调用 `repeat(s, times, sep)`。

## 输出格式

共输出 $q$ 行：

- `P1` / `P2` 输出对应的整数结果；
- `R1` / `R2` / `R3` 输出用方括号包裹的结果 `[结果]`（便于区分空字符串 `[]`）。

（输入输出均由判题机完成，你只需实现 `power` 和 `repeat`。）

## 与 C 的区别

- C 语言不支持函数默认参数，调用者每次都必须把所有参数写全，或者借助宏和多个辅助函数曲线实现。
- C++ 允许在函数声明/定义中从右向左连续为形参指定默认值，调用时可省略尾部参数，由编译器自动补全。
- 如果同时写了函数声明和定义，默认参数只能写在声明中（不可在声明和定义里重复写默认值）。
- 注意避免默认参数与函数重载混用导致调用二义性。

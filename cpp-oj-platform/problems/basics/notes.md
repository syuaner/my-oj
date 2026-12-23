# 从 C 到 C++：基础过渡

## 本章导读

如果你已经写过 C 语言，刚开始接触 C++ 时最容易延续的习惯就是「用 `.cpp` 的后缀继续写纯 C 代码」——依然用 `scanf`/`printf` 拼格式符、用 `char[]` 手算缓冲区长度、给功能相似的函数起一堆 `max_int` / `max_double` 的后缀。

本章的目标是帮你完成**第一阶段的思维切换**：在不引入类和面向对象之前，先掌握 C++ 在「基础语法与标准库工具」上相对 C 语言最直接、最实用的升级，包括：

- 类型安全的流式输入输出（`std::cin` / `std::cout` / `<iomanip>`）；
- 自动管理内存的字符串类型（`std::string` 与 `std::getline`）；
- 函数层面更简洁的接口设计（函数重载与默认参数）；
- 更现代的日常语法糖（内置 `bool`、`auto` 类型推导、范围 `for`）；
- 解决全局符号污染的命名空间（`namespace` 与作用域解析符 `::`）。

打牢这一章的 6 道题后，你就能写出干净、安全、地道的基础 C++ 代码，为下一章「引用与 `const`」做好铺垫。

---

## 核心概念

### 1. 类型安全的流式 I/O：`iostream` 与 `iomanip`

C++ 用流对象 `std::cin`（标准输入）和 `std::cout`（标准输出）替代 `scanf`/`printf`。编译器在编译期就能根据变量类型自动选择合适的读取与格式化逻辑，彻底消除 `%d` / `%lld` / `%lf` 写错导致的未定义行为。

控制浮点数输出精度需要包含 `<iomanip>`：

```cpp
#include <iomanip>
#include <iostream>
using namespace std;

int main() {
    ios::sync_with_stdio(false); // 关闭与 C stdio 的同步，显著加速
    cin.tie(nullptr);            // 解除 cin 与 cout 的绑定

    long long sum = 95;
    int n = 4;
    double avg = static_cast<double>(sum) / n;
    cout << sum << ' ' << fixed << setprecision(2) << avg << '\n';
    // 输出：95 23.75
}
```

几点实用习惯：
- 用 `'\n'` 替代 `std::endl`：`endl` 除了换行还会强制刷新缓冲区，在大数据量输出时非常慢；
- 用 `static_cast<double>(sum)` 替代 C 风格强转 `(double)sum`，意图更清晰且便于检索；
- 一旦关闭了 `sync_with_stdio(false)`，就**不要**在同一程序里混用 `cin`/`cout` 和 `scanf`/`printf`，否则输出顺序会错乱。

### 2. 字符串类型：`std::string` 与 `std::getline`

C 风格字符串本质是以 `'\0'` 结尾的 `char` 数组，长度需要 $O(n)$ 调用 `strlen`，拼接还要自己确保目标数组不越界。C++ 的 `std::string` 把长度和动态缓冲区封装在对象内部：

- **长度**：`s.size()` 或 `s.length()` 均为 $O(1)$；
- **读整行**：`std::getline(std::cin, s)` 会读到换行符为止并丢弃 `'\n'`，适合读取包含空格的句子；
- **查找子串**：`s.find(sub, pos)` 从下标 `pos` 开始向后搜索，找不到时返回常量 `std::string::npos`；
- **反转与变换**：配合 `<algorithm>` 的 `std::reverse(s.begin(), s.end())` 和 `<cctype>` 的 `std::toupper`；
- **比较与拼接**：直接使用 `==`、`!=`、`<`、`>`（按字典序比较）以及 `+` / `+=`。

统计**不重叠**子串出现次数的标准写法：

```cpp
size_t cnt = 0;
size_t pos = 0;
while ((pos = s.find(sub, pos)) != std::string::npos) {
    ++cnt;
    pos += sub.size(); // 跳过本次匹配，保证不重叠；若允许重叠则改为 ++pos
}
```

### 3. 函数重载（Function Overloading）

C++ 允许在同一作用域内定义多个**同名函数**，只要它们的**形参列表不同**（参数个数不同、参数类型不同或类型顺序不同）。编译器在编译期根据调用处的实参类型进行重载决议（Overload Resolution）：

```cpp
int maxOf(int a, int b) { return a >= b ? a : b; }
double maxOf(double a, double b) { return a >= b ? a : b; }
std::string maxOf(const std::string& a, const std::string& b) {
    return a >= b ? a : b;
}
```

需要注意两条规则：
1. **仅返回值类型不同**无法构成重载，因为调用者可以忽略返回值，编译器无法判断你想调用哪一个；
2. 遇到字面量时注意类型匹配，例如 `maxOf(1, 2.5)` 会因 `int` 与 `double` 混合而产生二义性编译错误。

### 4. 默认参数（Default Arguments）

在函数声明或定义中，可以为靠右的连续若干个形参指定默认值：

```cpp
long long power(long long base, int exp = 2);
std::string repeat(const std::string& s, int times = 2, const std::string& sep = "");
```

- 调用 `power(7)` 等价于 `power(7, 2)`；
- 调用 `repeat("hi")` 等价于 `repeat("hi", 2, "")`；
- 调用 `repeat("ab", 3)` 等价于 `repeat("ab", 3, "")`；
- **规则**：默认参数必须**从右向左连续**设置，不能出现 `void f(int a = 1, int b)` 这种左边有默认、右边没有的写法；若同时有声明和定义，默认值只能写在声明处，不可在定义处重复书写。

### 5. `bool`、`auto` 与范围 `for`

- `bool` 是 C++ 内置基本类型，取值 `true` / `false`，无需包含 `<stdbool.h>`；在 `cout` 中默认输出 `1`/`0`（加上 `boolalpha` 可输出 `true`/`false`）。
- `auto` 让编译器根据**初始化表达式**自动推导变量类型，例如 `auto x = 42;`（`int`）、`auto s = std::string("hi");`。注意 `auto` 变量声明时**必须初始化**。
- **范围 `for`（C++11）** 用于顺序遍历定长数组或标准容器（如 `std::vector`、`std::string`）：

```cpp
std::vector<int> a(n);
for (auto& x : a) std::cin >> x;  // 引用：直接修改原数组元素
for (auto x : a) {                // 值拷贝：适合只读 int/double 等基本类型
    if (isPrime(x)) ++cnt;
}
for (const auto& s : words) {     // const 引用：只读且避免大对象拷贝
    std::cout << s << '\n';
}
```

### 6. 命名空间（`namespace`）

大型项目中不同模块很容易出现同名函数（如圆的 `area` 和正方形的 `area`）。C++ 用 `namespace` 划分作用域，并通过作用域解析运算符 `::` 精确定位：

```cpp
namespace circle {
    double area(double r) { return 3.14159265358979323846 * r * r; }
}
namespace square {
    double area(double a) { return a * a; }
}
namespace geo {
namespace util { // C++17 也可简写为 namespace geo::util
    double clamp(double x, double lo, double hi) {
        if (x < lo) return lo;
        if (x > hi) return hi;
        return x;
    }
}
}
```

调用时显式写出 `circle::area(2.0)`、`square::area(3.5)` 或 `geo::util::clamp(x, lo, hi)`，既清晰又彻底消除全局重名。

---

## C 与 C++ 写法对照

| 常见场景 | C 语言写法 | C++ 推荐写法 | 核心改进 |
| :--- | :--- | :--- | :--- |
| 读写整数与小数 | `scanf("%lld", &x); printf("%.2f\n", avg);` | `cin >> x; cout << fixed << setprecision(2) << avg << '\n';` | 编译期类型检查，无需记忆格式符 |
| 读取含空格整行 | `fgets(buf, sizeof(buf), stdin);`（需手动去 `'\n'`） | `string s; getline(cin, s);` | 自动扩容，自动去掉行末换行 |
| 字符串长度与比较 | `strlen(s)`、`strcmp(a, b) == 0` | `s.size()`、`a == b` | $O(1)$ 取长度，语义直观安全 |
| 同逻辑不同类型 | `max_int` / `max_double` / `max_str` | 重载同名 `maxOf(...)` | 统一接口名，编译期自动分派 |
| 可选参数 | 传哨兵值（如 `-1`）或拆成多个函数 | `power(long long base, int exp = 2)` | 调用简洁，默认值一目了然 |
| 布尔类型 | `#include <stdbool.h>` 或用 `int` | 内置 `bool`、`true`、`false` | 语言原生支持，语义明确 |
| 遍历整个数组 | `for (int i = 0; i < n; ++i) use(a[i]);` | `for (auto x : a) use(x);` | 杜绝下标越界与手误写错上界 |
| 防止全局重名 | 加统一前缀 `circle_area`、`square_area` | `circle::area`、`square::area` | 作用域级隔离，支持嵌套组织 |

---

## 常见错误与判题提示

1. **`cin >>` 后紧接 `getline` 读到空行**
   `cin >> n` 会在输入缓冲区留下行末的 `'\n'`，若下一行立即调用 `getline(cin, s)`，它会立刻读到空串。需要先用 `cin.ignore(numeric_limits<streamsize>::max(), '\n')` 吃掉残留换行符。
2. **`std::string::size()` 是无符号类型 `size_t`**
   写 `s.size() - 1` 时若 `s` 为空，无符号下溢会变成极大正数；与 `int` 比较也可能触发有符号/无符号警告。遍历下标时用 `size_t` 或直接使用范围 `for`。
3. **`std::toupper` / `std::tolower` 的 `unsigned char` 陷阱**
   `<cctype>` 的字符分类与转换函数要求参数为 `EOF` 或 `unsigned char` 可表示的非负值，直接传有符号 `char` 在非 ASCII 字节下属于未定义行为。养成 `static_cast<char>(std::toupper(static_cast<unsigned char>(ch)))` 的安全写法。
4. **整数除法截断、`int` 溢出与 `std::pow` 精度误差**
   计算平均值写成 `sum / n` 会做整数除法，必须先转浮点；累加较大数组时要用 `long long`；计算整数幂切勿用 `std::pow`（`double` 仅有 53 位有效二进制精度，大整数会丢精度），应手写整数循环或快速幂。
5. **函数重载与默认参数的二义性**
   不要同时定义 `int f(int a)` 和 `int f(int a, int b = 0)`，否则 `f(1)` 会因无法唯一匹配而编译失败（CE）。
6. **在函数题里写了 `main()` 或漏写头文件**
   本 OJ 的**函数题**（`b03`、`b04`、`b06`）由判题机自带 `harness.cpp` 提供 `main()` 并 `#include` 你的代码。请只提交接口要求的函数或命名空间，不要写 `main()`，且用到 `std::string` 时记得 `#include <string>`。
7. **在函数题全局作用域滥用 `using namespace std;`**
   在完整程序题里写 `using namespace std;` 尚可接受，但在函数题里可能导致你定义的名字（例如 `clamp`、`count`、`max`）与标准库冲突。函数题中优先写 `std::string` 等带 `std::` 前缀的名字。

---

## 本章题目与知识点对应

| 序号 | 题目 | 题型 | 难度 | 核心知识点 |
| :---: | :--- | :---: | :---: | :--- |
| b01 | `b01-hello-iostream` 你好 iostream | 完整程序 | 入门 | `cin`/`cout`、`fixed` + `setprecision`、`long long` 防溢出 |
| b02 | `b02-string-basics` std::string 基础操作 | 完整程序 | 入门 | `getline`、`.size()`、`reverse`、`toupper`、`.find()` 不重叠计数 |
| b03 | `b03-overload` 函数重载 maxOf | 函数题 | 基础 | 同名函数重载、`const std::string&`、编译期重载决议 |
| b04 | `b04-default-args` 默认参数 power 与 repeat | 函数题 | 基础 | 从右向左默认参数、整数快速幂、字符串拼接 |
| b05 | `b05-bool-auto-rangefor` bool、auto 与范围 for：素数统计 | 完整程序 | 基础 | `bool`、`auto`、范围 `for`（强制要求）、素数判定 |
| b06 | `b06-namespace` 命名空间与嵌套命名空间 | 函数题 | 基础 | `namespace` 隔离同名函数、嵌套命名空间 `geo::util`、`::` |

## 题目描述

某公司有三类员工，请你设计抽象基类 `Employee` 及三个派生类，用多态统一核算薪资，并确保通过基类指针 `delete` 时不发生内存泄漏：

- 抽象基类 `Employee`：
  - 包含公开成员 `std::string name`；
  - 声明虚析构函数 `virtual ~Employee() = default;`；
  - 声明纯虚函数 `virtual double salary() const = 0;`。
- 派生类 `Manager`：构造函数 `Manager(const std::string& name, double base, double bonus)`，薪资为 $\text{base} + \text{bonus}$。
- 派生类 `Engineer`：构造函数 `Engineer(const std::string& name, double hourly, double hours)`，薪资为 $\text{hourly} \times \text{hours}$。
- 派生类 `Intern`：构造函数 `Intern(const std::string& name, double stipend)`，薪资为 $\text{stipend}$。

判题机会读入 $n$ 名员工信息，通过 `new` 创建对应的派生类对象并存入 `Employee*` 数组，按**薪资降序**（薪资相同按**姓名升序**）输出每位员工的姓名与薪资，最后通过 `Employee*` 逐个 `delete` 并检查是否发生内存泄漏。

## 输入格式

第一行一个正整数 $n$。

接下来 $n$ 行，每行描述一名员工：
- `M name base bonus`：经理；
- `E name hourly hours`：工程师；
- `I name stipend`：实习生。

## 输出格式

共 $n$ 行，按薪资从高到低（薪资差不超过 $10^{-9}$ 时按姓名字典序从小到大）输出：
每行输出 `name salary`（保留 2 位小数，空格分隔）。

（输入输出、排序与释放均由判题机完成，你只需定义上述 4 个类。）

## 与 C 的区别

- C 语言中如果要用“通用指针”管理不同员工结构体，只能使用无类型的 `void*` 或手动在结构体开头嵌入公共头并做强制类型转换，释放时必须记住真实类型再调用对应的 `destroy_xxx()` 函数。
- C++ 使用抽象基类（含纯虚函数 `= 0`）定义统一接口，编译器直接阻止实例化不完整的抽象基类（`std::is_abstract_v<Employee>`）。
- 只要基类声明了 `virtual ~Employee()`，即使只持有 `Employee*` 指针，`delete ptr` 也会先调用派生类析构函数，再逐层调用基类析构函数，自动释放派生类中包含的 `std::string` 或其他动态资源。

# 继承与多态

## 本章导读

从 C 语言过渡到 C++ 面向对象编程时，“继承与多态”是真正体现语言抽象能力的分水岭。在 C 语言中，如果你想把圆形、矩形、三角形放进同一个数组并统一计算面积，只能用 `enum + union` 打包结构体，再在每个处理函数里写长长的 `switch-case`；每当新增一种类型，所有 `switch` 都要同步修改，一旦漏掉一处就会埋下隐藏 Bug。

C++ 通过**公有继承（`public` inheritance）**、**虚函数（`virtual`）**与**抽象基类（纯虚函数 `= 0`）**，把“统一接口”和“各自实现”彻底解耦：调用方只需持有基类指针 `Base*` 或基类引用 `Base&`，就能在运行时自动派发到实际派生类的方法。这种“对扩展开放、对修改关闭”的结构，是大型 C++ 工程中最常用的核心设计手段之一。

学完本章后，你将掌握：
- 如何定义抽象基类与纯虚函数，避免不完整对象被直接实例化；
- 运行时多态（动态绑定）的触发条件、`vtable` 的基本直觉以及 `override` 的防错价值；
- 继承与组合并存时的严格构造顺序与析构顺序；
- 为什么多态基类几乎**必须**声明虚析构函数，以及忘记虚析构为何会导致内存泄漏；
- 如何使用 `dynamic_cast` 安全地把基类指针向下转型为派生类指针；
- 如何利用多态 + 虚析构构建可自动递归清理的表达式树（组合模式）。

## 核心概念

### 1. 公有继承与“是一个（is-a）”关系

当 `class Circle : public Shape` 声明后，`Circle` 继承了 `Shape` 的接口与成员。在语义上，一个 `Circle` 就是一个 `Shape`，因此派生类指针 `Circle*` 可以隐式转换为基类指针 `Shape*`（向上转型，总是安全）。

- **访问控制**：
  - `public` 成员：类外与派生类均可访问；
  - `protected` 成员：类外不可访问，但派生类内部可以访问；
  - `private` 成员：仅基类自身可以访问，派生类也不能直接读写，必须通过基类的构造函数或公有/保护接口间接操作。
- **派生类初始化基类**：派生类构造函数必须在初始化列表中调用基类构造函数，把公共属性交给基类初始化：

```cpp
class Employee {
public:
    std::string name;
    explicit Employee(std::string n) : name(std::move(n)) {}
    virtual ~Employee() = default;
    virtual double salary() const = 0;
};

class Manager : public Employee {
    double base_, bonus_;
public:
    Manager(const std::string& n, double base, double bonus)
        : Employee(n), base_(base), bonus_(bonus) {}
    double salary() const override { return base_ + bonus_; }
};
```

### 2. 虚函数、动态绑定与 `override`

普通成员函数采用**静态绑定**（编译期仅看指针或引用的声明类型）；只有被 `virtual` 修饰的成员函数，在通过**基类指针或基类引用**调用时，才会触发**动态绑定**（运行期通过对象的虚函数表指针 `vptr` 查 `vtable`，派发到对象的真实类型实现）。

- **纯虚函数与抽象基类**：在函数声明末尾写 `= 0` 即成为纯虚函数。包含至少一个纯虚函数的类称为**抽象基类**，不能直接创建对象（`Shape s;` 会编译报错），只能作为基类指针或引用使用。
- **`override` 说明符**（C++11）：强烈建议在派生类重写虚函数时一律加上 `override`。如果你不小心拼错函数名、漏写 `const` 或参数类型不一致，编译器会立刻报错，避免“以为重写了，其实只是隐藏了基类同名函数”的隐蔽错误。

```cpp
class Shape {
public:
    virtual ~Shape() = default;
    virtual double area() const = 0;
    virtual std::string name() const = 0;
};

class Rect : public Shape {
    double w_, h_;
public:
    Rect(double w, double h) : w_(w), h_(h) {}
    double area() const override { return w_ * h_; }
    std::string name() const override { return "Rect"; }
};
```

### 3. 虚析构函数与多态删除

当派生类对象通过 `new` 分配并交给基类指针管理时：

```cpp
Employee* p = new Manager("Employee_With_Long_Heap_String_Name", 12000, 3000);
delete p;
```

- 如果 `Employee` 的析构函数**不是** `virtual`，`delete p` 只会静态调用 `~Employee()`，完全跳过 `~Manager()`（未定义行为）。若派生类持有堆资源（例如子节点指针、动态数组、长字符串），这些资源将永久泄漏。
- 只要基类声明了 `virtual ~Employee() = default;`，`delete p` 就会先动态派发到 `~Manager()`，再逐层调用成员析构函数和 `~Employee()`，确保整条继承链的资源被完整回收。

### 4. 构造顺序与析构顺序

当 `Derived` 继承自 `Base` 且内部包含成员对象 `Member m_` 时，C++ 编译器严格保证对象生命周期顺序：

1. **构造顺序（由基到派、先成员后自身）**：
   1. 基类构造函数（`Base ctor`）；
   2. 类内非静态成员对象的构造函数，按**声明顺序**依次执行（`Member ctor`）；
   3. 派生类构造函数体（`Derived ctor`）。
2. **析构顺序（与构造顺序严格相反）**：
   1. 派生类析构函数体（`Derived dtor`）；
   2. 成员对象析构函数，按声明逆序执行（`Member dtor`）；
   3. 基类析构函数（`Base dtor`）。

下面是一段典型执行轨迹：

```cpp
{
    Derived d;  // 依次输出：Base ctor -> Member ctor -> Derived ctor
}               // 离开作用域：Derived dtor -> Member dtor -> Base dtor

Base* p = new Derived();  // Base ctor -> Member ctor -> Derived ctor
delete p;                 // 依赖 ~Base() 为 virtual：Derived dtor -> Member dtor -> Base dtor
```

### 5. 安全向下转型 `dynamic_cast`

当你持有一个 `Shape*` 指针，需要判断它背后是不是 `Circle` 并访问 `Circle` 独有的成员 `r` 时，应使用 `dynamic_cast<Circle*>(ptr)`：

```cpp
void growCircles(Shape** arr, int n, double d) {
    for (int i = 0; i < n; ++i) {
        if (Circle* c = dynamic_cast<Circle*>(arr[i])) {
            c->r += d;
        }
    }
}
```

- 若 `arr[i]` 实际指向 `Circle`（或其派生类），转型成功并返回非空 `Circle*`；
- 若 `arr[i]` 实际指向 `Rect` 或是 `nullptr`，转型安全返回 `nullptr`；
- 前提：基类必须至少有一个虚函数（多态类型），否则无法通过编译。

## C 与 C++ 写法对照

| 需求场景 | C 语言常见写法 | C++ 继承与多态写法 |
| --- | --- | --- |
| 统一存放不同图形 | `struct Shape { int type; union { ... } u; };` | `std::vector<Shape*>` 存 `new Circle` / `new Rect` |
| 按实际类型分派行为 | 每个函数手写 `switch (s->type)` | 基类声明 `virtual double area() const = 0;` 自动派发 |
| 统一销毁不同对象 | `switch (s->type)` 调 `free_xxx()` | 基类声明 `virtual ~Shape() = default;`，直接 `delete p` |
| 安全判断真实类型 | 手动维护 `type` 枚举并强转 `(Circle*)p` | `if (auto* c = dynamic_cast<Circle*>(p))` |
| 表达式树求值与释放 | `enum NodeKind` + 递归 `switch` | `Expr` 抽象基类 + 派生类 `eval()` 与递归虚析构 |

看一段直观对比——表达式树节点释放：

```c
/* C 语言：每新增一种运算符都要修改 eval_expr 与 free_expr 的 switch */
void free_expr(Expr* e) {
    if (!e) return;
    if (e->kind == KIND_ADD || e->kind == KIND_MUL) {
        free_expr(e->u.bin.left);
        free_expr(e->u.bin.right);
    } else if (e->kind == KIND_NEG) {
        free_expr(e->u.unary.child);
    }
    free(e);
}
```

```cpp
// C++：每个派生类只负责释放自己的直接子节点，delete root 自动级联释放整棵树
class Add : public Expr {
    Expr* left_;
    Expr* right_;
public:
    Add(Expr* l, Expr* r) : left_(l), right_(r) {}
    ~Add() override {
        delete left_;
        delete right_;
    }
    long long eval() const override { return left_->eval() + right_->eval(); }
};
```

## 常见错误与判题提示

1. **忘记写 `virtual` 析构函数**
   - 本章多道题目的判题机内置 `static_assert(std::has_virtual_destructor_v<Base>)`，编译期会直接拦截；开启 `memcheck` 的题目（`i02`、`i05`）还会统计未释放的内存块数量，直接报告泄漏。
2. **重写虚函数时漏写 `const`**
   - 基类是 `virtual double area() const = 0;`，如果派生类写成 `double area()`，函数签名不匹配，派生类仍会被视为抽象类而无法实例化。始终写 `const override` 可由编译器兜底。
3. **对象切片（Object Slicing）**
   - 把派生类按值赋给基类（`Shape s = circle;` 或 `std::vector<Base>` 存派生类）会切掉派生类独有的成员和虚表信息，完全失去多态。多态容器必须存**基类指针**（下一章还会升级为智能指针 `std::unique_ptr<Base>`）。
4. **用 C 风格强转代替 `dynamic_cast`**
   - `(Circle*)arr[i]` 不会在运行期校验类型，对 `Rect*` 强转后修改 `c->r` 会直接越界破坏内存。`i04` 还会通过规范检查强制要求使用 `dynamic_cast`。
5. **递归解析函数参数求值顺序坑**
   - 在 `i05` 中，不要写成 `return new Add(parse(in), parse(in));`！C++ 中函数实参求值顺序不受左到右保证，应先分两行求值再构造节点：
     ```cpp
     Expr* l = parse(in);
     Expr* r = parse(in);
     return new Add(l, r);
     ```
6. **在 `i03` 中忘记输出换行或拼错大小写**
   - `i03` 使用严格逐字节比对（`exact`），请确保日志精确为 `Base ctor\n`、`Member ctor\n`、`Derived ctor\n`、`Derived dtor\n`、`Member dtor\n`、`Base dtor\n`。

## 本章题目与知识点对应

| 题号 | 题目名称 | 难度 | 核心知识点 | 特别要求 |
| --- | --- | --- | --- | --- |
| `i01-shape-virtual` | 图形面积与虚函数多态 | 基础 | 抽象基类、纯虚函数、`override`、`Shape*` 多态遍历 | 浮点误差 `1e-6` |
| `i02-abstract-employee` | 抽象员工类与虚析构 | 进阶 | `is_abstract_v`、`has_virtual_destructor_v`、基类指针 `delete` | `memcheck` 无泄漏 |
| `i03-ctor-dtor-order` | 继承与组合的构造析构顺序 | 进阶 | 基类/成员/派生类构造析构顺序、虚析构验证 | 严格逐字节比对 |
| `i04-dynamic-cast` | 安全向下转型 dynamic_cast | 进阶 | `dynamic_cast<Circle*>`、空指针安全处理 | 必须使用 `dynamic_cast` |
| `i05-expr-tree` | 多态表达式树与递归析构 | 综合 | 组合模式、`parse(std::istream&)`、虚析构递归释放整棵树 | `memcheck` 无泄漏 |

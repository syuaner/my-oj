## 题目描述

请实现一个管理动态整型数组的类 `Buffer`（不要编写 `main`），完整支持 C++11 **五法则（Rule of Five）**：

- `explicit Buffer(std::size_t n = 0)`：当 `n == 0` 时不分配堆内存且 `data_ = nullptr`；当 `n > 0` 时用 `new int[n]{}` 分配并值初始化。
- `Buffer(const Buffer& other)` 与 `Buffer& operator=(const Buffer& other)`：执行深拷贝，互不影响，并正确处理自赋值与空缓冲区。
- `Buffer(Buffer&& other) noexcept` 与 `Buffer& operator=(Buffer&& other) noexcept`：零堆分配地接管 `other` 的内存资源，并将 `other` 置为 `size() == 0 && data() == nullptr`（移动赋值前须先释放自身原有内存，并处理自移动赋值）。
- `~Buffer()`：使用 `delete[]` 释放内存。
- 访问接口：`std::size_t size() const`、`int* data()`、`const int* data() const`、`int& operator[](std::size_t i)`、`const int& operator[](std::size_t i) const`。

判题机将通过 `memcheck::Scope` 严格验证：
1. 构造 `Buffer(0)` 不发生堆分配；
2. 拷贝构造（当 `size > 0`）期间仅发生 `1` 次堆分配，且修改拷贝对象不影响原对象；
3. 移动构造和移动赋值期间堆分配次数均为 `0`，原指针被直接接管，且移动后源对象满足 `size() == 0 && data() == nullptr`；
4. 所有对象销毁后没有内存泄漏或重复释放。

## 输入格式

第一行四个整数 $n, m, \text{idx}, \text{delta}$。

接下来 $n$ 个整数（数组 $a$）和 $m$ 个整数（数组 $b$）。

## 输出格式

共输出 4 行：
1. 原对象 `a` 的长度与元素和；
2. 拷贝修改后再经移动构造得到的对象 `moved` 的长度与元素和；
3. 由 `b` 经拷贝赋值与移动赋值得到的对象 `d` 的长度与元素和；
4. 若所有内存与移动语义检查全部通过，输出 `OK`。

（输入输出均由判题机完成，你只需实现 `class Buffer`。）

## 与 C 的区别

- C 语言中结构体赋值默认执行浅拷贝（按字节复制指针），若结构体持有堆内存，拷贝后两个结构体指向同一块内存，释放时会导致 double free；要实现“转移所有权”也只能靠程序员手动把旧指针设为 `NULL`。
- C++11 引入右值引用（`T&&`）与移动语义：当源对象是临时对象或被 `std::move` 标记为可窃取时，编译器自动选择移动构造/移动赋值，只需 $O(1)$ 交换指针即可完成资源转移，避免昂贵的深拷贝。
- 加上 `noexcept` 说明移动操作不会抛异常，使标准库容器（如 `std::vector` 扩容）敢于优先选择移动而非拷贝。

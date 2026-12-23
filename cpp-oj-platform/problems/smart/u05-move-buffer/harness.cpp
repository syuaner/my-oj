#include <cstddef>
#include <iostream>
#include <type_traits>
#include <utility>
#include <vector>

#include "memcheck.hpp"
#include "user.hpp"

static_assert(std::is_default_constructible_v<Buffer>, "Buffer 必须支持默认构造 Buffer()");
static_assert(!std::is_convertible_v<std::size_t, Buffer>, "构造函数 Buffer(std::size_t) 必须声明为 explicit");
static_assert(std::is_copy_constructible_v<Buffer>, "Buffer 必须支持拷贝构造");
static_assert(std::is_copy_assignable_v<Buffer>, "Buffer 必须支持拷贝赋值");
static_assert(std::is_nothrow_move_constructible_v<Buffer>, "移动构造必须声明为 noexcept");
static_assert(std::is_nothrow_move_assignable_v<Buffer>, "移动赋值必须声明为 noexcept");

static long long sumBuffer(const Buffer& buf) {
    long long s = 0;
    const int* p = buf.data();
    for (std::size_t i = 0; i < buf.size(); ++i) {
        if (p[i] != buf[i]) {
            std::cout << "data() 与 operator[] 数据不一致\n";
            std::exit(0);
        }
        s += buf[i];
    }
    return s;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    std::size_t n, m, idx;
    int delta;
    if (!(std::cin >> n >> m >> idx >> delta)) return 0;

    std::vector<int> va(n), vb(m);
    for (std::size_t i = 0; i < n; ++i) std::cin >> va[i];
    for (std::size_t i = 0; i < m; ++i) std::cin >> vb[i];

    bool ok = true;
    memcheck::Scope total_scope;
    {
        // 1. 测试空构造不分配内存
        {
            memcheck::Scope empty_scope;
            Buffer empty;
#ifdef CPP_OJ_MEMCHECK_HPP
            if (empty_scope.allocs() != 0) {
                std::cout << "默认构造 Buffer() 不应分配内存，且 size()==0、data()==nullptr\n";
                ok = false;
            }
#endif
            if (empty.size() != 0 || empty.data() != nullptr) {
                std::cout << "默认构造 Buffer() 不应分配内存，且 size()==0、data()==nullptr\n";
                ok = false;
            }
        }

        // 2. 构造 a 并写入数据
        Buffer a(n);
        if (a.size() != n || (n == 0 && a.data() != nullptr) || (n > 0 && a.data() == nullptr)) {
            std::cout << "Buffer(n) 构造后的 size() 或 data() 不符合要求\n";
            ok = false;
        }
        for (std::size_t i = 0; i < n; ++i) {
            a[i] = va[i];
        }

        // 3. 拷贝构造测试（验证 allocs == 1 且修改拷贝不影响原对象）
        memcheck::Scope copy_scope;
        Buffer c(a);
#ifdef CPP_OJ_MEMCHECK_HPP
        long long copy_allocs = copy_scope.allocs();
        if (n > 0 && copy_allocs != 1) {
            std::cout << "拷贝构造期间堆分配次数应为 1，实际为 " << copy_allocs << "\n";
            ok = false;
        }
        if (n == 0 && copy_allocs != 0) {
            std::cout << "空 Buffer 拷贝构造不应分配内存，实际分配次数为 " << copy_allocs << "\n";
            ok = false;
        }
#endif
        if (n > 0) {
            c[idx] += delta;
            if (a[idx] != va[idx]) {
                std::cout << "修改拷贝对象影响了原对象（发生了浅拷贝）\n";
                ok = false;
            }
        }

        // 4. 移动构造测试（验证 allocs == 0 且源对象置空）
        const int* old_c_ptr = c.data();
        memcheck::Scope move_ctor_scope;
        Buffer moved(std::move(c));
#ifdef CPP_OJ_MEMCHECK_HPP
        long long move_ctor_allocs = move_ctor_scope.allocs();
        if (move_ctor_allocs != 0) {
            std::cout << "移动构造不应分配内存，实际分配次数为 " << move_ctor_allocs << "\n";
            ok = false;
        }
#endif
        if (c.size() != 0 || c.data() != nullptr) {
            std::cout << "移动构造后源对象未置空（需要 size()==0 && data()==nullptr）\n";
            ok = false;
        }
        if (moved.size() != n || moved.data() != old_c_ptr) {
            std::cout << "移动构造未正确接管原内存指针\n";
            ok = false;
        }

        // 5. 拷贝赋值与自赋值测试
        Buffer b(m);
        for (std::size_t i = 0; i < m; ++i) {
            b[i] = vb[i];
        }
        Buffer& b_ref = b;
        b = b_ref;  // 自拷贝赋值

        Buffer d(n);
        d = b;
        if (d.size() != m) {
            std::cout << "拷贝赋值后 size() 不正确\n";
            ok = false;
        }
        if (m > 0 && d.data() == b.data()) {
            std::cout << "拷贝赋值发生了浅拷贝\n";
            ok = false;
        }

        // 6. 移动赋值与自移动赋值测试
        const int* old_b_ptr = b.data();
        memcheck::Scope move_assign_scope;
        d = std::move(b);
#ifdef CPP_OJ_MEMCHECK_HPP
        long long move_assign_allocs = move_assign_scope.allocs();
        if (move_assign_allocs != 0) {
            std::cout << "移动赋值不应分配内存，实际分配次数为 " << move_assign_allocs << "\n";
            ok = false;
        }
#endif
        if (b.size() != 0 || b.data() != nullptr) {
            std::cout << "移动赋值后源对象未置空（需要 size()==0 && data()==nullptr）\n";
            ok = false;
        }
        if (d.size() != m || d.data() != old_b_ptr) {
            std::cout << "移动赋值未正确接管原内存指针\n";
            ok = false;
        }
        Buffer& d_ref = d;
        d = std::move(d_ref);  // 自移动赋值

        if (ok) {
            std::cout << a.size() << ' ' << sumBuffer(a) << '\n';
            std::cout << moved.size() << ' ' << sumBuffer(moved) << '\n';
            std::cout << d.size() << ' ' << sumBuffer(d) << '\n';
            std::cout << "OK\n";
        }
    }

    long long leaked = total_scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

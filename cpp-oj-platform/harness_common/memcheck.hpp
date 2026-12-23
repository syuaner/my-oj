#ifndef CPP_OJ_MEMCHECK_HPP
#define CPP_OJ_MEMCHECK_HPP

#include <cstddef>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <new>

namespace memcheck {

inline long long g_live = 0;
inline long long g_total = 0;

namespace detail {

constexpr unsigned MAGIC_LIVE = 0xC0FFEE11u;
constexpr unsigned MAGIC_FREED = 0xDEAD5EEDu;

struct alignas(16) Header {
    unsigned magic;
    unsigned kind;  // 0 = scalar new/delete, 1 = array new[]/delete[]
    std::size_t size;
};

inline void fail(const char* msg) noexcept {
    std::cout.flush();
    std::fflush(stdout);
    std::fputs("[内存检查] ", stderr);
    std::fputs(msg, stderr);
    std::fputc('\n', stderr);
    std::fflush(stderr);
    std::_Exit(3);
}

inline void* alloc_impl(std::size_t n, unsigned kind, bool nothrow) {
    std::size_t bytes = n == 0 ? 1 : n;
    void* raw = std::malloc(sizeof(Header) + bytes);
    if (!raw) {
        if (nothrow) return nullptr;
        throw std::bad_alloc();
    }
    Header* h = static_cast<Header*>(raw);
    h->magic = MAGIC_LIVE;
    h->kind = kind;
    h->size = n;
    ++g_live;
    ++g_total;
    return static_cast<void*>(h + 1);
}

inline void free_impl(void* p, unsigned kind) noexcept {
    if (!p) return;
    Header* h = static_cast<Header*>(p) - 1;
    if (h->magic == MAGIC_FREED) {
        fail("同一块内存被 delete 了两次");
    }
    if (h->magic != MAGIC_LIVE) {
        fail("delete 了一个不是 new 得到的指针");
    }
    if (h->kind != kind) {
        if (h->kind == 1) {
            fail("new[] 分配的内存必须用 delete[] 释放");
        } else {
            fail("new 分配的内存必须用 delete 释放，不能用 delete[]");
        }
    }
    h->magic = MAGIC_FREED;
    --g_live;
    std::free(h);
}

}  // namespace detail

inline long long live() noexcept { return g_live; }
inline long long total() noexcept { return g_total; }

struct Scope {
    long long start_live;
    long long start_total;

    Scope() noexcept : start_live(live()), start_total(total()) {}

    long long leaked() const noexcept { return live() - start_live; }
    long long allocs() const noexcept { return total() - start_total; }
};

}  // namespace memcheck

void* operator new(std::size_t n) {
    return memcheck::detail::alloc_impl(n, 0, false);
}

void* operator new[](std::size_t n) {
    return memcheck::detail::alloc_impl(n, 1, false);
}

void* operator new(std::size_t n, const std::nothrow_t&) noexcept {
    return memcheck::detail::alloc_impl(n, 0, true);
}

void* operator new[](std::size_t n, const std::nothrow_t&) noexcept {
    return memcheck::detail::alloc_impl(n, 1, true);
}

void operator delete(void* p) noexcept {
    memcheck::detail::free_impl(p, 0);
}

void operator delete[](void* p) noexcept {
    memcheck::detail::free_impl(p, 1);
}

void operator delete(void* p, std::size_t) noexcept {
    memcheck::detail::free_impl(p, 0);
}

void operator delete[](void* p, std::size_t) noexcept {
    memcheck::detail::free_impl(p, 1);
}

void operator delete(void* p, const std::nothrow_t&) noexcept {
    memcheck::detail::free_impl(p, 0);
}

void operator delete[](void* p, const std::nothrow_t&) noexcept {
    memcheck::detail::free_impl(p, 1);
}

#endif  // CPP_OJ_MEMCHECK_HPP

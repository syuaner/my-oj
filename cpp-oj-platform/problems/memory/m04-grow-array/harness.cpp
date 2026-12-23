#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"

struct IntVec {
    int* data = nullptr;
    int size = 0;
    int cap = 0;
};

#include "user.hpp"

static_assert(std::is_same_v<decltype(&push), void (*)(IntVec&, int)>,
              "签名不对：需要 void push(IntVec& v, int x)");
static_assert(std::is_same_v<decltype(&popBack), void (*)(IntVec&)>,
              "签名不对：需要 void popBack(IntVec& v)");
static_assert(std::is_same_v<decltype(&get), int (*)(const IntVec&, int)>,
              "签名不对：需要 int get(const IntVec& v, int idx)");
static_assert(std::is_same_v<decltype(&destroy), void (*)(IntVec&)>,
              "签名不对：需要 void destroy(IntVec& v)");

struct Op {
    int kind;  // 0=PUSH, 1=POP, 2=GET, 3=SIZE
    int arg;
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;
    std::vector<Op> ops(q);
    for (int i = 0; i < q; ++i) {
        std::string cmd;
        std::cin >> cmd;
        if (cmd == "PUSH") {
            int x;
            std::cin >> x;
            ops[i] = {0, x};
        } else if (cmd == "POP") {
            ops[i] = {1, 0};
        } else if (cmd == "GET") {
            int idx;
            std::cin >> idx;
            ops[i] = {2, idx};
        } else {
            ops[i] = {3, 0};
        }
    }

    memcheck::Scope scope;
    IntVec v;
    int max_size = 0;
    for (int i = 0; i < q; ++i) {
        if (ops[i].kind == 0) {
            push(v, ops[i].arg);
            if (v.size > max_size) max_size = v.size;
        } else if (ops[i].kind == 1) {
            popBack(v);
        } else if (ops[i].kind == 2) {
            std::cout << get(v, ops[i].arg) << '\n';
        } else {
            std::cout << v.size << '\n';
        }
    }

#ifdef CPP_OJ_MEMCHECK_HPP
    if (max_size > 0) {
        long long ceil_log2 = 0;
        long long p = 1;
        while (p < max_size) {
            p <<= 1;
            ++ceil_log2;
        }
        long long limit = 2 * ceil_log2 + 5;
        long long allocs = scope.allocs();
        if (allocs > limit) {
            std::cout << "扩容次数过多：共分配了 " << allocs << " 次（上限 " << limit << "），请采用容量翻倍扩容\n";
        }
    }
#endif

    destroy(v);
    destroy(v);

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

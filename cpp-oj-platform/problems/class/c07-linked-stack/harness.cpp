#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"
#include "user.hpp"

static_assert(!std::is_copy_constructible_v<Stack> && !std::is_copy_assignable_v<Stack>,
              "Stack 必须禁止拷贝构造和拷贝赋值（使用 = delete）");

struct Op {
    int kind;  // 0=PUSH, 1=POP, 2=TOP, 3=SIZE, 4=EMPTY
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
        } else if (cmd == "TOP") {
            ops[i] = {2, 0};
        } else if (cmd == "SIZE") {
            ops[i] = {3, 0};
        } else {
            ops[i] = {4, 0};
        }
    }

    memcheck::Scope scope;
    {
        Stack st;
        for (int i = 0; i < q; ++i) {
            if (ops[i].kind == 0) {
                st.push(ops[i].arg);
            } else if (ops[i].kind == 1) {
                st.pop();
            } else if (ops[i].kind == 2) {
                const Stack& cr = st;
                std::cout << cr.top() << '\n';
            } else if (ops[i].kind == 3) {
                const Stack& cr = st;
                std::cout << cr.size() << '\n';
            } else {
                const Stack& cr = st;
                std::cout << (cr.empty() ? 1 : 0) << '\n';
            }
        }
    }

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

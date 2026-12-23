#include <cstddef>
#include <iostream>
#include <stdexcept>
#include <string>

#include "user.hpp"

template <class T>
void run_ops(int q) {
    Stack<T> st;
    const Stack<T>& cst = st;
    for (int i = 0; i < q; ++i) {
        std::string op;
        std::cin >> op;
        if (op == "PUSH") {
            T val;
            std::cin >> val;
            st.push(val);
        } else if (op == "POP") {
            try {
                st.pop();
            } catch (const std::out_of_range&) {
                std::cout << "error\n";
            }
        } else if (op == "TOP") {
            try {
                std::cout << cst.top() << '\n';
            } catch (const std::out_of_range&) {
                std::cout << "error\n";
            }
        } else if (op == "SIZE") {
            std::cout << cst.size() << '\n';
        } else if (op == "EMPTY") {
            std::cout << (cst.empty() ? "true\n" : "false\n");
        }
    }
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q1;
    if (!(std::cin >> q1)) return 0;
    run_ops<int>(q1);

    int q2;
    if (!(std::cin >> q2)) return 0;
    run_ops<std::string>(q2);
    return 0;
}

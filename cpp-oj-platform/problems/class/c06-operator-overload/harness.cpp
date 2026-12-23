#include <iostream>
#include <string>

#include "user.hpp"

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;
    for (int i = 0; i < q; ++i) {
        Fraction a, b;
        std::string op;
        std::cin >> a >> op >> b;
        if (op == "+") {
            std::cout << (a + b) << '\n';
        } else if (op == "-") {
            std::cout << (a - b) << '\n';
        } else if (op == "*") {
            std::cout << (a * b) << '\n';
        } else if (op == "/") {
            std::cout << (a / b) << '\n';
        } else if (op == "==") {
            std::cout << (a == b ? 1 : 0) << '\n';
        } else if (op == "<") {
            std::cout << (a < b ? 1 : 0) << '\n';
        }
    }
    return 0;
}

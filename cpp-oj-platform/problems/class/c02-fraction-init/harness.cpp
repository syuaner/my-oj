#include <iostream>
#include <string>
#include <type_traits>

#include "user.hpp"

static_assert(std::is_default_constructible_v<Fraction>,
              "Fraction 必须支持默认构造 Fraction()");
static_assert(std::is_constructible_v<Fraction, long long>,
              "Fraction 必须支持单参构造 Fraction(long long)");
static_assert(std::is_constructible_v<Fraction, long long, long long>,
              "Fraction 必须支持双参构造 Fraction(long long, long long)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;
    for (int i = 0; i < q; ++i) {
        std::string cmd;
        std::cin >> cmd;
        if (cmd == "DEF") {
            const Fraction f;
            std::cout << f.str() << '\n';
        } else if (cmd == "ONE") {
            long long a;
            std::cin >> a;
            const Fraction f(a);
            std::cout << f.str() << '\n';
        } else {
            long long a, b;
            std::cin >> a >> b;
            const Fraction f(a, b);
            std::cout << f.str() << '\n';
        }
    }
    return 0;
}

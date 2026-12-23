#include <iomanip>
#include <iostream>
#include <string>
#include <type_traits>

#include "user.hpp"

using IntMaxFn = int (*)(int, int);
using DoubleMaxFn = double (*)(double, double);
using StrMaxFn = std::string (*)(const std::string&, const std::string&);

static_assert(std::is_same_v<decltype(static_cast<IntMaxFn>(&maxOf)), IntMaxFn>,
              "缺少重载：int maxOf(int, int)");
static_assert(std::is_same_v<decltype(static_cast<DoubleMaxFn>(&maxOf)), DoubleMaxFn>,
              "缺少重载：double maxOf(double, double)");
static_assert(std::is_same_v<decltype(static_cast<StrMaxFn>(&maxOf)), StrMaxFn>,
              "缺少重载：std::string maxOf(const std::string&, const std::string&)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    IntMaxFn fi = static_cast<IntMaxFn>(&maxOf);
    DoubleMaxFn fd = static_cast<DoubleMaxFn>(&maxOf);
    StrMaxFn fs = static_cast<StrMaxFn>(&maxOf);
    (void)fi;
    (void)fd;
    (void)fs;

    int q;
    if (!(std::cin >> q)) return 0;
    std::cout << std::fixed << std::setprecision(2);
    for (int i = 0; i < q; ++i) {
        char tag;
        std::cin >> tag;
        if (tag == 'I') {
            int a, b;
            std::cin >> a >> b;
            std::cout << maxOf(a, b) << '\n';
        } else if (tag == 'D') {
            double a, b;
            std::cin >> a >> b;
            std::cout << maxOf(a, b) << '\n';
        } else if (tag == 'S') {
            std::string a, b;
            std::cin >> a >> b;
            std::cout << maxOf(a, b) << '\n';
        }
    }
    return 0;
}

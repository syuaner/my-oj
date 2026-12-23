#include <iomanip>
#include <iostream>
#include <type_traits>

#include "user.hpp"

static_assert(std::is_constructible_v<Rectangle, double, double>,
              "需要构造函数 Rectangle(double w, double h)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int T;
    if (!(std::cin >> T)) return 0;
    std::cout << std::fixed << std::setprecision(6);
    for (int i = 0; i < T; ++i) {
        double w, h, f;
        std::cin >> w >> h >> f;
        const Rectangle orig(w, h);
        Rectangle r(w, h);
        r.scale(f);
        std::cout << orig.area() << ' ' << orig.perimeter() << ' '
                  << r.area() << ' ' << r.perimeter() << '\n';
    }
    return 0;
}

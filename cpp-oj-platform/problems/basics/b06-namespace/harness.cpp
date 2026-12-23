#include <iomanip>
#include <iostream>
#include <type_traits>

#include "user.hpp"

static_assert(std::is_same_v<decltype(&circle::area), double (*)(double)>,
              "签名不对：需要 double circle::area(double r)");
static_assert(std::is_same_v<decltype(&square::area), double (*)(double)>,
              "签名不对：需要 double square::area(double a)");
static_assert(std::is_same_v<decltype(&geo::util::clamp), double (*)(double, double, double)>,
              "签名不对：需要 double geo::util::clamp(double x, double lo, double hi)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;
    std::cout << std::fixed << std::setprecision(8);
    for (int i = 0; i < q; ++i) {
        char cmd;
        std::cin >> cmd;
        if (cmd == 'C') {
            double r;
            std::cin >> r;
            std::cout << circle::area(r) << '\n';
        } else if (cmd == 'S') {
            double a;
            std::cin >> a;
            std::cout << square::area(a) << '\n';
        } else if (cmd == 'L') {
            double x, lo, hi;
            std::cin >> x >> lo >> hi;
            std::cout << geo::util::clamp(x, lo, hi) << '\n';
        }
    }
    return 0;
}

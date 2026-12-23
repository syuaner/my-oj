#include <iostream>
#include <type_traits>
#include <vector>

#include "user.hpp"

static_assert(std::is_same_v<decltype(&mySwap), void (*)(int&, int&)>,
              "签名不对：需要 void mySwap(int& a, int& b)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n, q;
    if (!(std::cin >> n >> q)) return 0;
    std::vector<int> a(n);
    for (int i = 0; i < n; ++i) {
        std::cin >> a[i];
    }
    for (int k = 0; k < q; ++k) {
        int i, j;
        std::cin >> i >> j;
        mySwap(a[i], a[j]);
    }
    for (int i = 0; i < n; ++i) {
        std::cout << a[i] << (i + 1 == n ? '\n' : ' ');
    }
    return 0;
}

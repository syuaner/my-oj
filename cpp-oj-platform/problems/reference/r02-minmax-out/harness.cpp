#include <iostream>
#include <type_traits>
#include <vector>

#include "user.hpp"

static_assert(std::is_same_v<decltype(&minMax), void (*)(const int*, int, int&, int&)>,
              "签名不对：需要 void minMax(const int* arr, int n, int& mn, int& mx)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int T;
    if (!(std::cin >> T)) return 0;
    for (int t = 0; t < T; ++t) {
        int n;
        std::cin >> n;
        std::vector<int> a(n);
        for (int i = 0; i < n; ++i) {
            std::cin >> a[i];
        }
        int mn = -1000000001;
        int mx = 1000000001;
        minMax(a.data(), n, mn, mx);
        std::cout << mn << ' ' << mx << '\n';
    }
    return 0;
}

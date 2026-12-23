#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "user.hpp"

static_assert(std::is_same_v<decltype(&at), int& (*)(int*, int, int)>,
              "签名不对：需要 int& at(int* arr, int n, int idx)");
static_assert(std::is_same_v<decltype(&maxRef), int& (*)(int*, int)>,
              "签名不对：需要 int& maxRef(int* arr, int n)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n, q;
    if (!(std::cin >> n >> q)) return 0;
    std::vector<int> a(n);
    for (int i = 0; i < n; ++i) {
        std::cin >> a[i];
    }
    for (int i = 0; i < q; ++i) {
        std::string cmd;
        std::cin >> cmd;
        if (cmd == "ADD") {
            int idx, v;
            std::cin >> idx >> v;
            at(a.data(), n, idx) += v;
        } else if (cmd == "SET") {
            int idx, v;
            std::cin >> idx >> v;
            at(a.data(), n, idx) = v;
        } else if (cmd == "ZERO") {
            maxRef(a.data(), n) = 0;
        } else if (cmd == "INCMAX") {
            int v;
            std::cin >> v;
            maxRef(a.data(), n) += v;
        }
    }
    for (int i = 0; i < n; ++i) {
        std::cout << a[i] << (i + 1 == n ? '\n' : ' ');
    }
    return 0;
}

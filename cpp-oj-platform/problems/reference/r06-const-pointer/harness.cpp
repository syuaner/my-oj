#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "user.hpp"

static_assert(std::is_same_v<decltype(&sum), int (*)(const int*, const int*)>,
              "签名不对：需要 int sum(const int* begin, const int* end)");
static_assert(std::is_same_v<decltype(&fill), void (*)(int*, int, int)>,
              "签名不对：需要 void fill(int* const p, int n, int v)");
static_assert(std::is_same_v<decltype(&findChar), const char* (*)(const char*, char)>,
              "签名不对：需要 const char* findChar(const char* s, char c)");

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
        if (cmd == "SUM") {
            int l, r;
            std::cin >> l >> r;
            const int* base = a.data();
            std::cout << sum(base + l, base + r) << '\n';
        } else if (cmd == "FILL") {
            int l, len, v;
            std::cin >> l >> len >> v;
            fill(a.data() + l, len, v);
        } else if (cmd == "FIND") {
            std::string s;
            char ch;
            std::cin >> s >> ch;
            const char* res = findChar(s.c_str(), ch);
            if (res == nullptr) {
                std::cout << -1 << '\n';
            } else {
                std::cout << (res - s.c_str()) << '\n';
            }
        }
    }
    return 0;
}

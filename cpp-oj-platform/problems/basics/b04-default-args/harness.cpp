#include <iostream>
#include <string>
#include <type_traits>

#include "user.hpp"

static_assert(std::is_same_v<decltype(&power), long long (*)(long long, int)>,
              "签名不对：需要 long long power(long long base, int exp = 2)");
static_assert(std::is_same_v<decltype(&repeat),
                             std::string (*)(const std::string&, int, const std::string&)>,
              "签名不对：需要 std::string repeat(const std::string& s, int times = 2, const std::string& sep = \"\")");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;
    for (int i = 0; i < q; ++i) {
        std::string cmd;
        std::cin >> cmd;
        if (cmd == "P1") {
            long long base;
            std::cin >> base;
            std::cout << power(base) << '\n';
        } else if (cmd == "P2") {
            long long base;
            int exp;
            std::cin >> base >> exp;
            std::cout << power(base, exp) << '\n';
        } else if (cmd == "R1") {
            std::string s;
            std::cin >> s;
            std::cout << '[' << repeat(s) << "]\n";
        } else if (cmd == "R2") {
            std::string s;
            int times;
            std::cin >> s >> times;
            std::cout << '[' << repeat(s, times) << "]\n";
        } else if (cmd == "R3") {
            std::string s, sep;
            int times;
            std::cin >> s >> times >> sep;
            std::cout << '[' << repeat(s, times, sep) << "]\n";
        }
    }
    return 0;
}

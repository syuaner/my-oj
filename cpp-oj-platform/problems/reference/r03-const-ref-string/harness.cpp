#include <iostream>
#include <limits>
#include <string>
#include <type_traits>

#include "user.hpp"

static_assert(std::is_same_v<decltype(&countVowels), int (*)(const std::string&)>,
              "签名不对：需要 int countVowels(const std::string& s)");
static_assert(std::is_same_v<decltype(&toUpperInPlace), void (*)(std::string&)>,
              "签名不对：需要 void toUpperInPlace(std::string& s)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int T;
    if (!(std::cin >> T)) return 0;
    std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');

    // 验证 const 引用可绑定临时对象
    volatile int check_temp = countVowels(std::string("aei"));
    (void)check_temp;

    for (int i = 0; i < T; ++i) {
        std::string s;
        std::getline(std::cin, s);
        int cnt = countVowels(s);
        toUpperInPlace(s);
        std::cout << cnt << '\n' << s << '\n';
    }
    return 0;
}

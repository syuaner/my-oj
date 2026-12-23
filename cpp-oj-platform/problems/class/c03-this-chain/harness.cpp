#include <iostream>
#include <string>
#include <type_traits>

#include "user.hpp"

static_assert(std::is_same_v<decltype(std::declval<StringBuilder&>().append(std::string())), StringBuilder&>,
              "append(const std::string&) 必须返回 StringBuilder&");
static_assert(std::is_same_v<decltype(std::declval<StringBuilder&>().append(0)), StringBuilder&>,
              "append(int) 必须返回 StringBuilder&");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;
    StringBuilder sb;
    for (int i = 0; i < q; ++i) {
        std::string cmd;
        std::cin >> cmd;
        if (cmd == "S") {
            std::string s;
            std::cin >> s;
            sb.append(s);
        } else if (cmd == "I") {
            int x;
            std::cin >> x;
            sb.append(x);
        } else if (cmd == "CHAIN") {
            std::string s1, s2;
            int x;
            std::cin >> s1 >> x >> s2;
            sb.append(s1).append(x).append(s2);
        } else if (cmd == "SHOW") {
            const StringBuilder& ref = sb;
            std::cout << '[' << ref.str() << "]\n";
        } else if (cmd == "CLEAR") {
            sb.clear();
        }
    }
    return 0;
}

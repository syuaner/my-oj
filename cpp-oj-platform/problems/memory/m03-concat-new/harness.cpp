#include <iostream>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

#include "memcheck.hpp"
#include "user.hpp"

static_assert(std::is_same_v<decltype(&concatNew), char* (*)(const char*, const char*)>,
              "签名不对：需要 char* concatNew(const char* a, const char* b)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int T;
    if (!(std::cin >> T)) return 0;
    std::string dummy;
    std::getline(std::cin, dummy);

    std::vector<std::pair<std::string, std::string>> cases(T);
    for (int i = 0; i < T; ++i) {
        std::getline(std::cin, cases[i].first);
        std::getline(std::cin, cases[i].second);
    }

    memcheck::Scope scope;
    for (int i = 0; i < T; ++i) {
        char* res = concatNew(cases[i].first.c_str(), cases[i].second.c_str());
        if (res == nullptr) {
            std::cout << "concatNew 返回了 nullptr\n";
            return 0;
        }
        std::cout << '[' << res << "]\n";
        delete[] res;
    }

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

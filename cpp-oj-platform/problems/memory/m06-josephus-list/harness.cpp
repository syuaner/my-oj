#include <iostream>
#include <type_traits>
#include <utility>
#include <vector>

#include "memcheck.hpp"
#include "user.hpp"

static_assert(std::is_same_v<decltype(&josephus), int (*)(int, int)>,
              "签名不对：需要 int josephus(int n, int k)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int T;
    if (!(std::cin >> T)) return 0;
    std::vector<std::pair<int, int>> cases(T);
    for (int i = 0; i < T; ++i) {
        std::cin >> cases[i].first >> cases[i].second;
    }

    for (int i = 0; i < T; ++i) {
        int n = cases[i].first;
        int k = cases[i].second;
        memcheck::Scope scope;
        int ans = josephus(n, k);
#ifdef CPP_OJ_MEMCHECK_HPP
        long long allocs = scope.allocs();
        long long leaked = scope.leaked();
        if (allocs < n) {
            std::cout << "未检测到循环链表动态分配（需要至少分配 " << n << " 个结点，实际 " << allocs << " 次）\n";
            return 0;
        }
        if (leaked != 0) {
            std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
            return 0;
        }
#endif
        std::cout << ans << '\n';
    }
    return 0;
}

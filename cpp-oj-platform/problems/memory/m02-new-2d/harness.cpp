#include <iostream>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"
#include "user.hpp"

static_assert(std::is_same_v<decltype(&make2D), int** (*)(int, int)>,
              "签名不对：需要 int** make2D(int r, int c)");
static_assert(std::is_same_v<decltype(&free2D), void (*)(int**, int)>,
              "签名不对：需要 void free2D(int** p, int r)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int r, c;
    if (!(std::cin >> r >> c)) return 0;

    std::vector<int> raw(static_cast<std::size_t>(r) * c);
    for (int i = 0; i < r * c; ++i) {
        std::cin >> raw[i];
    }
    std::vector<long long> row_sum(r, 0);
    std::vector<long long> col_sum(c, 0);

    memcheck::Scope scope;
    int** mat = make2D(r, c);
    if (mat == nullptr) {
        std::cout << "make2D 返回了 nullptr\n";
        return 0;
    }
    for (int i = 0; i < r; ++i) {
        for (int j = 0; j < c; ++j) {
            mat[i][j] = raw[static_cast<std::size_t>(i) * c + j];
        }
    }
    for (int i = 0; i < r; ++i) {
        for (int j = 0; j < c; ++j) {
            row_sum[i] += mat[i][j];
            col_sum[j] += mat[i][j];
        }
    }
    for (int i = 0; i < r; ++i) {
        std::cout << row_sum[i] << (i + 1 == r ? '\n' : ' ');
    }
    for (int j = 0; j < c; ++j) {
        std::cout << col_sum[j] << (j + 1 == c ? '\n' : ' ');
    }
    for (int j = 0; j < c; ++j) {
        for (int i = 0; i < r; ++i) {
            std::cout << mat[i][j] << (i + 1 == r ? '\n' : ' ');
        }
    }

    free2D(mat, r);
    free2D(nullptr, 0);

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

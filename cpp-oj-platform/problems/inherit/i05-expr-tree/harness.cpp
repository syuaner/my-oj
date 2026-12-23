#include <iostream>
#include <sstream>
#include <string>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"
#include "user.hpp"

static_assert(std::has_virtual_destructor_v<Expr>,
              "Expr 必须声明虚析构函数");
static_assert(std::is_abstract_v<Expr>,
              "Expr 必须是抽象基类");
static_assert(std::is_base_of_v<Expr, Num>, "Num 必须继承自 Expr");
static_assert(std::is_base_of_v<Expr, Add>, "Add 必须继承自 Expr");
static_assert(std::is_base_of_v<Expr, Mul>, "Mul 必须继承自 Expr");
static_assert(std::is_base_of_v<Expr, Neg>, "Neg 必须继承自 Expr");
static_assert(std::is_same_v<decltype(&parse), Expr* (*)(std::istream&)>,
              "签名不对：需要 Expr* parse(std::istream& in)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int T;
    if (!(std::cin >> T)) return 0;
    std::string dummy;
    std::getline(std::cin, dummy);

    std::vector<std::string> lines(static_cast<std::size_t>(T));
    for (int i = 0; i < T; ++i) {
        std::getline(std::cin, lines[i]);
    }

    for (int i = 0; i < T; ++i) {
        std::istringstream iss(lines[i]);
        memcheck::Scope scope;
        Expr* root = parse(iss);
        if (root == nullptr) {
            std::cout << "parse 返回了 nullptr\n";
            return 0;
        }
        std::cout << root->eval() << '\n';
        delete root;

        long long leaked = scope.leaked();
        if (leaked != 0) {
            std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
            return 0;
        }
    }
    return 0;
}

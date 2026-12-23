#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "user.hpp"

static_assert(std::has_virtual_destructor_v<Base>,
              "Base 必须声明虚析构函数");
static_assert(std::is_base_of_v<Base, Derived>,
              "Derived 必须继承自 Base");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;

    for (int i = 0; i < q; ++i) {
        std::string op;
        std::cin >> op;
        if (op == "STACK") {
            Derived d;
            (void)d;
        } else if (op == "HEAP") {
            Base* p = new Derived();
            delete p;
        } else if (op == "BASE") {
            Base b;
            (void)b;
        } else if (op == "BATCH") {
            int k;
            std::cin >> k;
            std::vector<Base*> arr;
            arr.reserve(static_cast<std::size_t>(k));
            for (int j = 0; j < k; ++j) {
                arr.push_back(new Derived());
            }
            for (Base* p : arr) {
                delete p;
            }
        }
    }
    return 0;
}

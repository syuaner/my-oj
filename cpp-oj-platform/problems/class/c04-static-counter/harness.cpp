#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"
#include "user.hpp"

static_assert(std::is_default_constructible_v<Widget>, "Widget 需要默认构造函数");
static_assert(std::is_copy_constructible_v<Widget>, "Widget 需要拷贝构造函数");
static_assert(std::is_same_v<decltype(&Widget::alive), int (*)()>, "需要 static int Widget::alive()");
static_assert(std::is_same_v<decltype(&Widget::created), int (*)()>, "需要 static int Widget::created()");

struct Op {
    int kind;  // 0=NEW, 1=COPY, 2=DEL, 3=SCOPE, 4=STAT
    int arg;
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;
    std::vector<Op> ops(q);
    for (int i = 0; i < q; ++i) {
        std::string cmd;
        std::cin >> cmd;
        if (cmd == "NEW") {
            ops[i] = {0, 0};
        } else if (cmd == "COPY") {
            int id;
            std::cin >> id;
            ops[i] = {1, id};
        } else if (cmd == "DEL") {
            int id;
            std::cin >> id;
            ops[i] = {2, id};
        } else if (cmd == "SCOPE") {
            ops[i] = {3, 0};
        } else {
            ops[i] = {4, 0};
        }
    }

    std::vector<Widget*> pool(q, nullptr);
    int next_id = 0;

    memcheck::Scope scope;
    for (int i = 0; i < q; ++i) {
        if (ops[i].kind == 0) {
            pool[next_id++] = new Widget();
        } else if (ops[i].kind == 1) {
            pool[next_id++] = new Widget(*pool[ops[i].arg]);
        } else if (ops[i].kind == 2) {
            delete pool[ops[i].arg];
            pool[ops[i].arg] = nullptr;
        } else if (ops[i].kind == 3) {
            {
                Widget a;
                Widget b(a);
                Widget c = b;
                (void)c;
                std::cout << Widget::alive() << ' ' << Widget::created() << '\n';
            }
        } else {
            std::cout << Widget::alive() << ' ' << Widget::created() << '\n';
        }
    }

    for (int i = 0; i < next_id; ++i) {
        delete pool[i];
        pool[i] = nullptr;
    }

    if (Widget::alive() != 0) {
        std::cout << "所有对象销毁后 alive 应为 0，实际为 " << Widget::alive() << '\n';
    }
    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

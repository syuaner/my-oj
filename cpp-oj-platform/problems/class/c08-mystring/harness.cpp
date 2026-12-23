#include <cstddef>
#include <cstring>
#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"
#include "user.hpp"

static_assert(std::is_default_constructible_v<MyString>, "MyString 需要默认构造");
static_assert(std::is_constructible_v<MyString, const char*>, "MyString 需要 const char* 构造");
static_assert(std::is_copy_constructible_v<MyString>, "MyString 需要拷贝构造");
static_assert(std::is_copy_assignable_v<MyString>, "MyString 需要拷贝赋值");

struct Op {
    int kind;  // 0=DEF, 1=SET, 2=COPY, 3=ASSIGN, 4=ADD, 5=MOD, 6=EQ, 7=SHOW
    int a;
    int b;
    int c;
    char ch;
    std::string text;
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
        if (cmd == "DEF") {
            int id;
            std::cin >> id;
            ops[i] = {0, id, 0, 0, 0, ""};
        } else if (cmd == "SET") {
            int id;
            std::string t;
            std::cin >> id >> t;
            if (t == "-") t.clear();
            ops[i] = {1, id, 0, 0, 0, t};
        } else if (cmd == "COPY") {
            int dst, src;
            std::cin >> dst >> src;
            ops[i] = {2, dst, src, 0, 0, ""};
        } else if (cmd == "ASSIGN") {
            int dst, src;
            std::cin >> dst >> src;
            ops[i] = {3, dst, src, 0, 0, ""};
        } else if (cmd == "ADD") {
            int dst, a, b;
            std::cin >> dst >> a >> b;
            ops[i] = {4, dst, a, b, 0, ""};
        } else if (cmd == "MOD") {
            int id, idx;
            char ch;
            std::cin >> id >> idx >> ch;
            ops[i] = {5, id, idx, 0, ch, ""};
        } else if (cmd == "EQ") {
            int a, b;
            std::cin >> a >> b;
            ops[i] = {6, a, b, 0, 0, ""};
        } else {
            int id;
            std::cin >> id;
            ops[i] = {7, id, 0, 0, 0, ""};
        }
    }

    memcheck::Scope scope;
    MyString* slots[8] = {nullptr, nullptr, nullptr, nullptr, nullptr, nullptr, nullptr, nullptr};

    for (int i = 0; i < q; ++i) {
        const Op& op = ops[i];
        if (op.kind == 0) {
            delete slots[op.a];
            slots[op.a] = new MyString();
        } else if (op.kind == 1) {
            delete slots[op.a];
            slots[op.a] = new MyString(op.text.c_str());
        } else if (op.kind == 2) {
            MyString* fresh = new MyString(*slots[op.b]);
            delete slots[op.a];
            slots[op.a] = fresh;
        } else if (op.kind == 3) {
            if (slots[op.a] == nullptr) slots[op.a] = new MyString();
            *slots[op.a] = *slots[op.b];
        } else if (op.kind == 4) {
            if (slots[op.a] == nullptr) slots[op.a] = new MyString();
            *slots[op.a] = *slots[op.b] + *slots[op.c];
        } else if (op.kind == 5) {
            (*slots[op.a])[static_cast<std::size_t>(op.b)] = op.ch;
        } else if (op.kind == 6) {
            const MyString& ca = *slots[op.a];
            const MyString& cb = *slots[op.b];
            std::cout << (ca == cb ? 1 : 0) << '\n';
        } else {
            const MyString& cr = *slots[op.a];
            if (std::strlen(cr.c_str()) != cr.size()) {
                std::cout << "c_str() 与 size() 不一致\n";
                return 0;
            }
            if (cr.size() > 0 && cr[0] != cr.c_str()[0]) {
                std::cout << "const operator[] 与 c_str() 不一致\n";
                return 0;
            }
            std::cout << cr.size() << " [" << cr << "]\n";
        }
    }

    {
        MyString nullTest(nullptr);
        if (nullTest.size() != 0 || nullTest.c_str()[0] != '\0') {
            std::cout << "MyString(nullptr) 应构造为空串\n";
        }
    }

    for (int i = 0; i < 8; ++i) {
        delete slots[i];
        slots[i] = nullptr;
    }

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

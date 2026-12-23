#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"
#include "user.hpp"

static_assert(std::is_copy_constructible_v<IntArray>, "IntArray 必须可拷贝构造");
static_assert(std::is_copy_assignable_v<IntArray>, "IntArray 必须可拷贝赋值");

struct Op {
    int kind;  // 0=MAKE, 1=COPY, 2=ASSIGN, 3=SET, 4=GET, 5=SIZE, 6=DUMP
    int a;
    int b;
    int c;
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
        if (cmd == "MAKE") {
            int id, n;
            std::cin >> id >> n;
            ops[i] = {0, id, n, 0};
        } else if (cmd == "COPY") {
            int dst, src;
            std::cin >> dst >> src;
            ops[i] = {1, dst, src, 0};
        } else if (cmd == "ASSIGN") {
            int dst, src;
            std::cin >> dst >> src;
            ops[i] = {2, dst, src, 0};
        } else if (cmd == "SET") {
            int id, idx, val;
            std::cin >> id >> idx >> val;
            ops[i] = {3, id, idx, val};
        } else if (cmd == "GET") {
            int id, idx;
            std::cin >> id >> idx;
            ops[i] = {4, id, idx, 0};
        } else if (cmd == "SIZE") {
            int id;
            std::cin >> id;
            ops[i] = {5, id, 0, 0};
        } else {
            int id;
            std::cin >> id;
            ops[i] = {6, id, 0, 0};
        }
    }

    memcheck::Scope scope;
    IntArray* slots[8] = {nullptr, nullptr, nullptr, nullptr, nullptr, nullptr, nullptr, nullptr};

    for (int i = 0; i < q; ++i) {
        const Op& op = ops[i];
        if (op.kind == 0) {
            delete slots[op.a];
            slots[op.a] = new IntArray(op.b);
        } else if (op.kind == 1) {
            IntArray* fresh = new IntArray(*slots[op.b]);
            delete slots[op.a];
            slots[op.a] = fresh;
        } else if (op.kind == 2) {
            *slots[op.a] = *slots[op.b];
        } else if (op.kind == 3) {
            slots[op.a]->at(op.b) = op.c;
        } else if (op.kind == 4) {
            const IntArray& cr = *slots[op.a];
            std::cout << cr.at(op.b) << '\n';
        } else if (op.kind == 5) {
            const IntArray& cr = *slots[op.a];
            std::cout << cr.size() << '\n';
        } else {
            const IntArray& cr = *slots[op.a];
            if (cr.size() == 0) {
                std::cout << "EMPTY\n";
            } else {
                for (int k = 0; k < cr.size(); ++k) {
                    std::cout << cr.at(k) << (k + 1 == cr.size() ? '\n' : ' ');
                }
            }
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

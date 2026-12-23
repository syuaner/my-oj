#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"

struct Node {
    int val;
    Node* next;
};

#include "user.hpp"

static_assert(std::is_same_v<decltype(&insertAt), void (*)(Node*&, int, int)>,
              "签名不对：需要 void insertAt(Node*& head, int pos, int v)");
static_assert(std::is_same_v<decltype(&eraseAt), void (*)(Node*&, int)>,
              "签名不对：需要 void eraseAt(Node*& head, int pos)");
static_assert(std::is_same_v<decltype(&find), int (*)(Node*, int)>,
              "签名不对：需要 int find(Node* head, int v)");
static_assert(std::is_same_v<decltype(&clear), void (*)(Node*&)>,
              "签名不对：需要 void clear(Node*& head)");

struct Op {
    int kind;  // 0=INS, 1=DEL, 2=FIND, 3=PRINT, 4=CLEAR
    int a;
    int b;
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
        if (cmd == "INS") {
            int pos, val;
            std::cin >> pos >> val;
            ops[i] = {0, pos, val};
        } else if (cmd == "DEL") {
            int pos;
            std::cin >> pos;
            ops[i] = {1, pos, 0};
        } else if (cmd == "FIND") {
            int val;
            std::cin >> val;
            ops[i] = {2, val, 0};
        } else if (cmd == "PRINT") {
            ops[i] = {3, 0, 0};
        } else {
            ops[i] = {4, 0, 0};
        }
    }

    memcheck::Scope scope;
    Node* head = nullptr;
    for (int i = 0; i < q; ++i) {
        if (ops[i].kind == 0) {
            insertAt(head, ops[i].a, ops[i].b);
        } else if (ops[i].kind == 1) {
            eraseAt(head, ops[i].a);
        } else if (ops[i].kind == 2) {
            std::cout << find(head, ops[i].a) << '\n';
        } else if (ops[i].kind == 3) {
            if (head == nullptr) {
                std::cout << "EMPTY\n";
            } else {
                for (Node* cur = head; cur != nullptr; cur = cur->next) {
                    std::cout << cur->val << (cur->next ? ' ' : '\n');
                }
            }
        } else {
            clear(head);
        }
    }

    clear(head);
    clear(head);

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

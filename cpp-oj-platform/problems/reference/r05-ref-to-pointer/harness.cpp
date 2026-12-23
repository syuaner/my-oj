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

static_assert(std::is_same_v<decltype(&pushFront), void (*)(Node*&, int)>,
              "签名不对：需要 void pushFront(Node*& head, int v)");
static_assert(std::is_same_v<decltype(&popFront), void (*)(Node*&)>,
              "签名不对：需要 void popFront(Node*& head)");

struct Op {
    int kind;  // 0=PUSH, 1=POP, 2=PRINT
    int val;
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;
    std::vector<Op> ops;
    ops.reserve(static_cast<std::size_t>(q));
    for (int i = 0; i < q; ++i) {
        std::string cmd;
        std::cin >> cmd;
        if (cmd == "PUSH") {
            int v;
            std::cin >> v;
            ops.push_back({0, v});
        } else if (cmd == "POP") {
            ops.push_back({1, 0});
        } else if (cmd == "PRINT") {
            ops.push_back({2, 0});
        }
    }

    memcheck::Scope scope;
    Node* head = nullptr;
    for (const auto& op : ops) {
        if (op.kind == 0) {
            pushFront(head, op.val);
        } else if (op.kind == 1) {
            popFront(head);
        } else {
            if (head == nullptr) {
                std::cout << "EMPTY\n";
            } else {
                Node* cur = head;
                bool first = true;
                while (cur != nullptr) {
                    if (!first) std::cout << ' ';
                    first = false;
                    std::cout << cur->val;
                    cur = cur->next;
                }
                std::cout << '\n';
            }
        }
    }

    while (head != nullptr) {
        Node* nxt = head->next;
        delete head;
        head = nxt;
    }

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

#include <iostream>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"

struct Node {
    int val;
    Node* next;
};

#include "user.hpp"

static_assert(std::is_same_v<decltype(&reverseList), void (*)(Node*&)>,
              "签名不对：需要 void reverseList(Node*& head)");
static_assert(std::is_same_v<decltype(&middle), Node* (*)(Node*)>,
              "签名不对：需要 Node* middle(Node* head)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int T;
    if (!(std::cin >> T)) return 0;
    std::vector<std::vector<int>> groups(static_cast<std::size_t>(T));
    for (int t = 0; t < T; ++t) {
        int n;
        std::cin >> n;
        groups[t].resize(static_cast<std::size_t>(n));
        for (int i = 0; i < n; ++i) {
            std::cin >> groups[t][i];
        }
    }

    memcheck::Scope scope;
    for (int t = 0; t < T; ++t) {
        Node* head = nullptr;
        Node* tail = nullptr;
        for (int v : groups[t]) {
            Node* node = new Node{v, nullptr};
            if (head == nullptr) {
                head = tail = node;
            } else {
                tail->next = node;
                tail = node;
            }
        }

        Node* m1 = middle(head);
        if (m1 == nullptr) {
            std::cout << "NONE ";
        } else {
            std::cout << m1->val << ' ';
        }

        reverseList(head);

        Node* m2 = middle(head);
        if (m2 == nullptr) {
            std::cout << "NONE\n";
        } else {
            std::cout << m2->val << '\n';
        }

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

        while (head != nullptr) {
            Node* nxt = head->next;
            delete head;
            head = nxt;
        }
    }

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

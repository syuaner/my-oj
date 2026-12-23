#include <memory>
#include <utility>
#include <vector>

void pushFront(std::unique_ptr<Node>& head, int v) {
    auto node = std::make_unique<Node>();
    node->val = v;
    node->next = std::move(head);
    head = std::move(node);
}

void popFront(std::unique_ptr<Node>& head) {
    if (!head) return;
    head = std::move(head->next);
}

void reverse(std::unique_ptr<Node>& head) {
    std::unique_ptr<Node> prev = nullptr;
    std::unique_ptr<Node> curr = std::move(head);
    while (curr) {
        std::unique_ptr<Node> next = std::move(curr->next);
        curr->next = std::move(prev);
        prev = std::move(curr);
        curr = std::move(next);
    }
    head = std::move(prev);
}

std::vector<int> toVector(const std::unique_ptr<Node>& head) {
    std::vector<int> out;
    for (const Node* p = head.get(); p != nullptr; p = p->next.get()) {
        out.push_back(p->val);
    }
    return out;
}

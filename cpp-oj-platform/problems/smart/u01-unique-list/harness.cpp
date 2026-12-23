#include <iostream>
#include <memory>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

#include "memcheck.hpp"

struct Node {
    int val;
    std::unique_ptr<Node> next;
};

#include "user.hpp"

static_assert(std::is_same_v<decltype(&pushFront), void (*)(std::unique_ptr<Node>&, int)>,
              "签名不对：需要 void pushFront(std::unique_ptr<Node>& head, int v)");
static_assert(std::is_same_v<decltype(&popFront), void (*)(std::unique_ptr<Node>&)>,
              "签名不对：需要 void popFront(std::unique_ptr<Node>& head)");
static_assert(std::is_same_v<decltype(&reverse), void (*)(std::unique_ptr<Node>&)>,
              "签名不对：需要 void reverse(std::unique_ptr<Node>& head)");
static_assert(std::is_same_v<decltype(&toVector), std::vector<int> (*)(const std::unique_ptr<Node>&)>,
              "签名不对：需要 std::vector<int> toVector(const std::unique_ptr<Node>& head)");

struct Cmd {
    int type;  // 0=PUSH, 1=POP, 2=REV, 3=DUMP
    int val;
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;

    std::vector<Cmd> cmds;
    cmds.reserve(static_cast<std::size_t>(q));
    std::string op;
    for (int i = 0; i < q; ++i) {
        std::cin >> op;
        if (op == "PUSH") {
            int v;
            std::cin >> v;
            cmds.push_back({0, v});
        } else if (op == "POP") {
            cmds.push_back({1, 0});
        } else if (op == "REV") {
            cmds.push_back({2, 0});
        } else if (op == "DUMP") {
            cmds.push_back({3, 0});
        }
    }

    memcheck::Scope scope;
    {
        std::unique_ptr<Node> head;
        for (const auto& cmd : cmds) {
            if (cmd.type == 0) {
                pushFront(head, cmd.val);
            } else if (cmd.type == 1) {
                popFront(head);
            } else if (cmd.type == 2) {
                reverse(head);
            } else if (cmd.type == 3) {
                std::vector<int> vals = toVector(head);
                if (vals.empty()) {
                    std::cout << "EMPTY\n";
                } else {
                    for (std::size_t i = 0; i < vals.size(); ++i) {
                        std::cout << vals[i] << (i + 1 == vals.size() ? '\n' : ' ');
                    }
                }
            }
        }
        head.reset();
    }

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

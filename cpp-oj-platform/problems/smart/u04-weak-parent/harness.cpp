#include <iostream>
#include <memory>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"

struct TreeNode {
    int id;
    std::weak_ptr<TreeNode> parent;
    std::vector<std::shared_ptr<TreeNode>> children;
};

#include "user.hpp"

static_assert(std::is_same_v<decltype(&addChild),
                             std::shared_ptr<TreeNode> (*)(const std::shared_ptr<TreeNode>&, int)>,
              "签名不对：需要 std::shared_ptr<TreeNode> addChild(const std::shared_ptr<TreeNode>& parent, int childId)");
static_assert(std::is_same_v<decltype(&depth), int (*)(const std::shared_ptr<TreeNode>&)>,
              "签名不对：需要 int depth(const std::shared_ptr<TreeNode>& node)");
static_assert(std::is_same_v<decltype(&pathToRoot),
                             std::vector<int> (*)(const std::shared_ptr<TreeNode>&)>,
              "签名不对：需要 std::vector<int> pathToRoot(const std::shared_ptr<TreeNode>& node)");

struct Edge {
    int parent_idx;
    int child_id;
};

struct Query {
    char op;
    int idx;
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n, q, rootId;
    if (!(std::cin >> n >> q >> rootId)) return 0;

    std::vector<Edge> edges;
    edges.reserve(static_cast<std::size_t>(n > 0 ? n - 1 : 0));
    for (int i = 1; i < n; ++i) {
        int p, cid;
        std::cin >> p >> cid;
        edges.push_back({p, cid});
    }

    std::vector<Query> queries;
    queries.reserve(static_cast<std::size_t>(q));
    for (int i = 0; i < q; ++i) {
        char op;
        int idx;
        std::cin >> op >> idx;
        queries.push_back({op, idx});
    }

    memcheck::Scope scope;
    {
        std::vector<std::shared_ptr<TreeNode>> nodes;
        nodes.reserve(static_cast<std::size_t>(n));
        auto root = std::make_shared<TreeNode>();
        root->id = rootId;
        nodes.push_back(root);

        for (const auto& e : edges) {
            auto child = addChild(nodes[static_cast<std::size_t>(e.parent_idx)], e.child_id);
            if (!child) {
                std::cout << "addChild 返回了空指针\n";
                return 0;
            }
            nodes.push_back(child);
        }

        for (const auto& qr : queries) {
            const auto& node = nodes[static_cast<std::size_t>(qr.idx)];
            if (qr.op == 'D') {
                std::cout << depth(node) << '\n';
            } else {
                std::vector<int> path = pathToRoot(node);
                for (std::size_t i = 0; i < path.size(); ++i) {
                    std::cout << path[i] << (i + 1 == path.size() ? '\n' : ' ');
                }
            }
        }

        root.reset();
        nodes.clear();
    }

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

#include <memory>
#include <vector>

std::shared_ptr<TreeNode> addChild(const std::shared_ptr<TreeNode>& parent, int childId) {
    auto child = std::make_shared<TreeNode>();
    child->id = childId;
    child->parent = parent;
    parent->children.push_back(child);
    return child;
}

int depth(const std::shared_ptr<TreeNode>& node) {
    int d = 0;
    std::shared_ptr<TreeNode> cur = node;
    while (cur) {
        auto p = cur->parent.lock();
        if (!p) break;
        ++d;
        cur = p;
    }
    return d;
}

std::vector<int> pathToRoot(const std::shared_ptr<TreeNode>& node) {
    std::vector<int> path;
    std::shared_ptr<TreeNode> cur = node;
    while (cur) {
        path.push_back(cur->id);
        cur = cur->parent.lock();
    }
    return path;
}

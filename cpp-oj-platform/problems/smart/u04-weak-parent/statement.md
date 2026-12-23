## 题目描述

判题机已提供如下用智能指针表示的多叉树节点结构：

```cpp
struct TreeNode {
    int id;
    std::weak_ptr<TreeNode> parent;
    std::vector<std::shared_ptr<TreeNode>> children;
};
```

其中父节点通过 `std::shared_ptr<TreeNode>` 拥有子节点，而子节点通过 `std::weak_ptr<TreeNode>` 弱引用父节点，以打破父子之间的循环引用。

请你实现以下 3 个函数（不要编写 `main`，不要重复定义 `TreeNode`）：

- `std::shared_ptr<TreeNode> addChild(const std::shared_ptr<TreeNode>& parent, int childId)`：用 `std::make_shared<TreeNode>()` 创建新子节点，设置 `child->id = childId` 和 `child->parent = parent`，将 `child` 加入 `parent->children` 并返回 `child`。
- `int depth(const std::shared_ptr<TreeNode>& node)`：返回 `node` 的深度（根节点深度为 `0`），通过 `parent.lock()` 沿父指针向上计数。
- `std::vector<int> pathToRoot(const std::shared_ptr<TreeNode>& node)`：返回从 `node` 到根节点的 `id` 序列（首元素为 `node->id`，末元素为根节点的 `id`）。

判题机会在 `memcheck::Scope` 下建树并执行全部查询，最后释放根节点及所有外部引用，验证 `leaked() == 0`（无内存泄漏）。

## 输入格式

第一行三个整数 $n, q, \text{rootId}$，分别表示节点总数、查询次数和根节点的 `id`（根节点创建序号为 `0`）。

接下来 $n - 1$ 行，第 $i$ 行（$1 \le i \le n - 1$）两个整数 $\text{parentIdx}, \text{childId}$，表示把 `id` 为 $\text{childId}$ 的新节点挂载到序号为 $\text{parentIdx}$ 的节点下，新节点获得序号 $i$。

接下来 $q$ 行，每行一条查询：
- `D idx`：查询序号为 `idx` 的节点深度；
- `P idx`：查询序号为 `idx` 的节点到根节点的 `id` 路径。

## 输出格式

对每条 `D idx` 输出一行一个整数；对每条 `P idx` 输出一行若干个整数（以单个空格分隔）。

（输入输出均由判题机完成，你只需实现上述 3 个函数。）

## 与 C 的区别

- 在 C 语言中，树节点通常保存裸指针 `parent*` 和 `children**`，虽然也能向上回溯，但必须手写后序遍历逐个 `free` 所有节点，且父节点被释放后子节点的 `parent*` 会变成悬空指针。
- 在 C++ 中，如果父子双方都用 `std::shared_ptr` 互相持有，两者的引用计数永远不会归零，导致整棵树发生**循环引用内存泄漏**。
- 将回指父节点的指针改为 `std::weak_ptr` 后，不增加强引用计数；需要访问父节点时调用 `parent.lock()` 获得一个临时的 `std::shared_ptr`，既能安全检查父节点是否仍存活，又能在根节点释放时让整棵树自动级联析构。

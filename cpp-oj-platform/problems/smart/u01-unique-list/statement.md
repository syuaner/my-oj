## 题目描述

判题机已提供如下用 `std::unique_ptr` 管理后继节点的单链表结构：

```cpp
struct Node {
    int val;
    std::unique_ptr<Node> next;
};
```

请你实现以下 4 个函数（不要编写 `main`，不要重复定义 `Node`）：

- `void pushFront(std::unique_ptr<Node>& head, int v)`：用 `std::make_unique` 创建值为 `v` 的新节点并插入链表头部。
- `void popFront(std::unique_ptr<Node>& head)`：删除当前头节点；若链表为空则什么也不做。
- `void reverse(std::unique_ptr<Node>& head)`：原地反转整条链表（不得重新分配节点，通过 `std::move` 改变节点连接关系）。
- `std::vector<int> toVector(const std::unique_ptr<Node>& head)`：按从头到尾的顺序返回链表中所有节点的 `val`。

判题机会执行一系列链表操作并在结束后调用 `head.reset()`，同时通过内存检查验证没有任何内存泄漏。

## 输入格式

第一行一个正整数 $q$，表示操作次数。

接下来 $q$ 行，每行一条操作命令：
- `PUSH v`：调用 `pushFront(head, v)`；
- `POP`：调用 `popFront(head)`；
- `REV`：调用 `reverse(head)`；
- `DUMP`：调用 `toVector(head)` 并输出当前链表。

## 输出格式

对每条 `DUMP` 命令输出一行：若链表为空输出 `EMPTY`，否则输出从头到尾所有节点的 `val`，以单个空格分隔。

（输入输出均由判题机完成，你只需实现上述 4 个函数。）

## 与 C 的区别

- 在 C 语言中，单链表节点由 `malloc` 分配、`Node**` 修改头指针，删除节点或销毁整条链表都必须手写循环逐个 `free`，稍有遗漏就会内存泄漏。
- 在 C++ 中，每个节点的 `next` 是 `std::unique_ptr<Node>`，表达“前驱节点独占后继节点的所有权”。修改连接关系只需用 `std::move` 转移所有权；当旧头节点不再被任何 `unique_ptr` 指向（如 `head = std::move(head->next)` 或 `head.reset()`）时，内存会自动释放。
- 只读遍历链表不需要拥有节点，使用 `head.get()` 获取非拥有型裸指针即可，不要把 `unique_ptr` 拷贝出来（它也禁止拷贝）。

## 题目描述

判题机已定义单链表节点：

```cpp
struct Node {
    int val;
    Node* next;
};
```

请使用**指针引用（`Node*&`）**实现以下两个单链表操作函数：

1. `void pushFront(Node*& head, int v)`：用 `new` 创建一个值为 `v` 的新节点，并将其插入链表头部，使 `head` 指向该新节点；
2. `void popFront(Node*& head)`：如果链表为空（`head == nullptr`），直接安全返回；否则将当前头节点从链表移除并用 `delete` 释放其内存，同时让 `head` 指向下一个节点。

判题机会从空链表开始按指令依次调用你的函数，在程序结束时释放剩余节点并检测是否存在**内存泄漏**或**非法释放**。

## 输入格式

第一行一个正整数 $q$，表示指令条数。

接下来 $q$ 行，每行一条指令：

- `PUSH v`：调用 `pushFront(head, v)`；
- `POP`：调用 `popFront(head)`；
- `PRINT`：从头到尾输出链表所有元素（若链表为空输出 `EMPTY`）。

## 输出格式

每遇到一条 `PRINT` 指令输出一行：链表为空时输出 `EMPTY`，否则输出以空格分隔的所有节点值。

（输入输出与剩余节点清理由判题机完成，你只需实现 `pushFront` 和 `popFront`。）

## 与 C 的区别

- C 语言想在函数内修改调用方的头指针 `head`，必须传**二级指针** `Node** head`，调用时写 `pushFront(&head, v)`，函数内到处是 `*head` 与 `(*head)->next`，既拗口又易出错。
- C++ 使用**指针的引用** `Node*& head`：它就是调用方 `head` 指针变量本身的别名，调用直接写 `pushFront(head, v)`，函数内直接读写 `head` 和 `head->next`。
- 节点内存用 `new Node{v, head}` 申请、`delete old` 释放，替代 C 的 `malloc`/`free`。

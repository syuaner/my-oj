## 题目描述

判题机已定义单链表节点：

```cpp
struct Node {
    int val;
    Node* next;
};
```

请实现以下两个单链表函数：

1. `void reverseList(Node*& head)`：
   将链表**原地反转**，并把新的表头写回指针引用 `head`。若链表为空或仅有 1 个节点，保持不变。
2. `Node* middle(Node* head)`：
   返回链表的中间节点指针：
   - 若链表为空，返回 `nullptr`；
   - 若链表长度为奇数 $2k+1$，返回正中间节点（0-based 下标 $k$）；
   - 若链表长度为偶数 $2k$，返回**后半段的第一个节点**（0-based 下标 $k$，即标准快慢指针从 `head` 同时出发、`fast` 每次走两步、`slow` 每次走一步所得的节点）。

判题机会对每组测试数据构造链表，依次调用 `middle(head)`、`reverseList(head)`、再次调用 `middle(head)`，输出反转后的链表，最后释放全部节点并检查内存泄漏。

## 输入格式

第一行一个正整数 $T$，表示数据组数。

接下来 $T$ 组数据，每组先给出一个非负整数 $n$；若 $n > 0$，下一行给出 $n$ 个整数表示链表节点值（若 $n = 0$ 则无该行）。

## 输出格式

每组数据输出两行：

- 第一行两个结果：反转前的中点节点值、反转后的中点节点值（若返回 `nullptr` 则输出 `NONE`）；
- 第二行输出反转后的完整链表元素（空链表输出 `EMPTY`）。

（输入输出与节点构建/释放均由判题机完成，你只需实现 `reverseList` 和 `middle`。）

## 与 C 的区别

- 在 C 语言中，`reverseList` 要么写成 `Node* reverseList(Node* head)` 靠调用方记得接收返回值，要么写成 `void reverseList(Node** head)` 用繁琐的二级指针。
- C++ 中可以用 `void reverseList(Node*& head)` 直接原地更新调用方的头指针，而不需要修改表头的 `middle(Node* head)` 则传普通指针 `Node*`，接口意图一目了然。
- 用 `nullptr` 替代 C 的 `NULL`，避免整型 `0` 与空指针混淆。

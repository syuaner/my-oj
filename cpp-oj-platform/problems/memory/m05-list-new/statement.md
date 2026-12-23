## 题目描述

判题机已为你定义好单链表结点结构体：

```cpp
struct Node {
    int val;
    Node* next;
};
```

请你使用 `new` 和 `delete` 实现单链表的四个基础操作：

- `void insertAt(Node*& head, int pos, int v)`：在 0-based 下标 `pos` 处插入值为 `v` 的新结点。若 `pos <= 0` 则插入到表头；若 `pos` 大于当前链表长度则插入到表尾。
- `void eraseAt(Node*& head, int pos)`：删除 0-based 下标 `pos` 处的结点并 `delete` 释放其内存；若 `pos < 0` 或 `pos >= len` 则忽略。
- `int find(Node* head, int v)`：查找第一个值等于 `v` 的结点并返回其 0-based 下标；找不到返回 `-1`。
- `void clear(Node*& head)`：释放链表中的所有结点，并将 `head` 置为 `nullptr`。

判题机将在全部操作完成后调用 `clear(head)`，并检查是否存在**内存泄漏**或**重复释放**。

## 输入格式

第一行一个正整数 $Q$，表示操作次数。

接下来 $Q$ 行，每行是一条指令：
- `INS pos val`：调用 `insertAt(head, pos, val)`；
- `DEL pos`：调用 `eraseAt(head, pos)`；
- `FIND val`：输出 `find(head, val)`；
- `PRINT`：按顺序输出链表中所有元素（空格分隔），空链表输出 `EMPTY`；
- `CLEAR`：调用 `clear(head)`。

## 输出格式

对于每条 `FIND` 和 `PRINT` 指令输出一行结果。

（输入输出与最终 `clear` 均由判题机完成，你只需实现上述四个函数。）

## 与 C 的区别

- C 语言修改头指针通常必须传入二级指针 `Node** head`，函数里到处是 `*head`；C++ 提供了**指针引用 `Node*& head`**，直接赋值 `head = ...` 就能修改调用方的头指针，可读性大幅提升。
- 结点分配使用 `new Node{v, head}`（聚合初始化）一步完成分配与赋值，不再需要 `malloc(sizeof(Node))` 后再逐个字段赋值。
- 释放单个结点使用 `delete p;`，切勿与数组释放 `delete[]` 混淆。

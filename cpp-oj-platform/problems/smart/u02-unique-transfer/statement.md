## 题目描述

系统中有两个任务队列（编号 `0` 和 `1`），每个队列使用 `std::vector<std::unique_ptr<Task>>` 存放任务对象，其中：

```cpp
struct Task {
    int id;
    std::string name;
};
```

请编写完整程序，依次处理 $q$ 条命令：

- `ADD q id name`：使用 `std::make_unique` 创建一个 `Task`，追加到队列 `q` 的队尾；
- `MOVE from to`：将队列 `from` 的队尾任务用 `std::move` 转移到队列 `to` 的队尾（若 `from` 为空则忽略；若 `from == to` 则队列不变）；
- `DROP q`：丢弃队列 `q` 的队尾任务（若队列为空则忽略）；
- `SHOW q`：按从队头到队尾的顺序输出队列 `q` 中的所有任务，每个任务格式为 `id:name`，任务间用单个空格分隔；若队列为空则输出 `EMPTY`。

## 输入格式

第一行一个正整数 $q$，表示命令总数。

接下来 $q$ 行，每行一条上述格式的命令。

## 输出格式

对每条 `SHOW q` 命令输出一行，表示队列 `q` 当前的所有任务（或 `EMPTY`）。

## 与 C 的区别

- 在 C 语言中，把一个 `Task*` 从数组 A 移到数组 B 后，必须小心翼翼地把数组 A 的指针置空或删除元素，同时牢记“现在由数组 B 负责 `free`”，否则极易产生悬空指针或重复释放（double free）。
- 在 C++ 中，`std::unique_ptr<Task>` 把**独占所有权**写入类型系统：不能拷贝，只能通过 `std::move` 显式转移所有权。转移后原 `unique_ptr` 自动变为 `nullptr`，`pop_back()` 丢弃元素时也会自动释放堆内存。
- 使用范围 `for` 遍历 `std::vector<std::unique_ptr<Task>>` 时，必须写 `for (const auto& task : queues[q])`，因为按值遍历会触发拷贝构造导致编译失败。

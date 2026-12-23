# CPP-OJ · C→C++ 过渡训练平台

一个**零依赖、本地运行、专为半屏阅读设计**的 C++ 过渡刷题与判题平台。面向已掌握 C 语言基础（结构体、指针、链表）的学习者，聚焦 **C 与 C++ 的核心差异**（引用、const、new/delete、类与三法则、继承多态、STL 迭代器、智能指针与移动语义）。

- **7 大章节、43 道阶梯难度题目**（每题 10 个测试点、满分 100），指针与内存相关内容占比高。
- **每章配套知识点总结**（`notes.md`）：含核心概念、C 与 C++ 写法对照表、常见错误与判题提示、本章题目导航。
- **双题型支持**：完整程序（`full`）与函数/类实现题（`function`，只需写函数或类，判题机自动包含 `user.hpp` 并做签名 `static_assert` 校验）。
- **代码规范检查（`RULE`）与内存检查（`memcheck.hpp`）**：自动拦截误用 `malloc`/`free`/`scanf`/`printf`、函数题误写 `main`，并捕获内存泄漏、重复释放、`new[]`/`delete` 混用。
- **半屏友好界面**：700–960px 宽度下采用可折叠章节抽屉 + 顶置「题面 | 代码 | 结果 | 记录」标签页，支持深浅色主题切换与断网运行。

## 快速开始

需要 Windows + Python 3.10+ + MinGW-w64 的 `g++`（支持 C++17，已加入 PATH，或设置环境变量 `CPP_OJ_GXX`）。

```powershell
cd cpp-oj-platform
python oj.py
```

浏览器打开 <http://127.0.0.1:8082/>，或直接双击 `start-oj.cmd`。

若 8082 端口被占用：`python oj.py serve --port 8083`。

## 两种题型

1. **完整程序（`full`）**：编写包含 `main()` 的完整 C++ 程序，从标准输入读取数据并输出到标准输出。
2. **函数/类补全题（`function`）**：类似课程机考形式，编辑器默认给出包含 `main()` 的完整可编译代码（可直接复制到 VS Code 本地调试）。你只需在 `// >>> BEGIN USER CODE` 与 `// <<< END USER CODE` 标记之间补全函数或类，无需改动 `main()`。提交整份代码时，判题机会自动提取两个标记之间的内容保存为 `user.hpp`，并配合官方 `harness.cpp`（含 `static_assert` 签名校验与 `memcheck.hpp` 内存检查）编译评测；同时依然兼容命令行直接提交纯函数代码（`solution.cpp`）。

## 判题规则

- **编译**：`g++ -std=c++17 -O2 -pipe -Wall -Wextra -static -I harness_common -o main.exe main.cpp`。警告不视为错误，编译失败判 `CE`。
- **规范检查（`RULE`）**：编译前先剥离注释与字符串/字符字面量，再执行题目的 `forbid` / `require` 规则（函数题自动禁止定义 `main(`）。不通过直接判 `RULE`，0 分。
- **内存检查（`memcheck.hpp`）**：涉及动态内存或智能指针的题目由 `harness.cpp` 引入 `memcheck.hpp` 替换全局 `operator new/delete`：
  - 重复释放、`new[]` 与 `delete` 混用、释放非法指针 → 退出码 3，判 `RE`，`stderr` 输出 `[内存检查] ...`；
  - 结束时仍有未释放块 → `stdout` 输出 `内存泄漏：还有 N 块内存没有 delete`，判 `WA`。
- **运行与限制**：每测试点独立进程，Windows 下按 CPU 时间判 `TLE`（墙钟时间仅作兜底），Job Object 限制内存，输出超 1 MiB 判 `OLE`，非零退出码判 `RE`。
- **输出比对**：默认 `tokens`（忽略行末空格与多余空行），部分题目使用 `float:1e-6` 或 `exact`。

## 题库总览（7 章 · 43 题）

### 01. 从 C 到 C++：基础过渡（`basics` · 6 题）

| 编号 | 题目 | 题型 | 难度 | 主要考点 |
| --- | --- | --- | --- | --- |
| b01 | 你好 iostream | 完整 | ★ | `cin`/`cout`、`fixed`、`setprecision` |
| b02 | std::string 基础操作 | 完整 | ★ | `getline`、`std::string` 常用方法 |
| b03 | 函数重载 | 函数 | ★★ | 同名函数多类型重载 |
| b04 | 默认参数 | 函数 | ★★ | 默认参数顺序与缺省调用 |
| b05 | bool、auto 与范围 for | 完整 | ★★ | `bool`、`auto`、范围 `for` |
| b06 | 命名空间 | 函数 | ★★ | `namespace` 与嵌套命名空间 |

### 02. 引用与 const（`reference` · 7 题）

| 编号 | 题目 | 题型 | 难度 | 主要考点 |
| --- | --- | --- | --- | --- |
| r01 | 引用版交换 | 函数 | ★ | 左值引用参数 `int&` |
| r02 | 引用输出参数求最值 | 函数 | ★ | `const int*` + 引用输出参数 |
| r03 | const 引用与原地修改 | 函数 | ★★ | `const std::string&` vs `std::string&` |
| r04 | 返回引用 | 函数 | ★★★ | 返回左值引用参与赋值运算 |
| r05 | 指针引用替代二级指针 | 函数 | ★★★ | `Node*&`、`new`/`delete`（对照 `Node**`） |
| r06 | const 指针与 nullptr | 函数 | ★★★ | `const int*`、`int* const`、`nullptr` |
| r07 | 链表逆置与中点（引用版） | 函数 | ★★★★ | `Node*&` 原地翻转 + 快慢指针 |

### 03. new / delete 与动态内存（`memory` · 6 题）

| 编号 | 题目 | 题型 | 难度 | 主要考点 |
| --- | --- | --- | --- | --- |
| m01 | new[] 动态数组排序 | 完整 | ★ | `new int[n]` / `delete[]` |
| m02 | new[] 动态二维数组 | 函数 | ★★ | `int**` 逐行分配与逆序 `delete[]` |
| m03 | new[] 拼接 C 字符串 | 函数 | ★★ | 堆分配 `char*` 与调用方释放 |
| m04 | 倍增动态数组 | 函数 | ★★★ | 手写扩容与分配次数检查 |
| m05 | new/delete 单链表操作 | 函数 | ★★★ | 链表插删查清与防泄漏 |
| m06 | 循环链表约瑟夫环 | 函数 | ★★★★ | 循环链表动态结点与全量释放 |

### 04. 类与对象（`class` · 8 题）

| 编号 | 题目 | 题型 | 难度 | 主要考点 |
| --- | --- | --- | --- | --- |
| c01 | 矩形类封装 | 函数 | ★ | `private` 封装、构造函数、`const` 成员函数 |
| c02 | 分数类与初始化列表 | 函数 | ★★ | 成员初始化列表、约分与规范化 |
| c03 | this 指针与链式调用 | 函数 | ★★ | 返回 `*this` 引用 |
| c04 | 静态成员对象计数器 | 函数 | ★★★ | `static` 成员统计存活与创建总数 |
| c05 | 三法则与深拷贝数组 | 函数 | ★★★★ | 拷贝构造、拷贝赋值（自赋值）、析构 |
| c06 | 分数运算符重载 | 函数 | ★★★ | `+ - * / == <` 与 `<<`/`>>` |
| c07 | 链式栈与禁止拷贝 | 函数 | ★★★ | RAII 析构释放、`= delete` 禁拷贝 |
| c08 | 手写 MyString | 函数 | ★★★★★ | `char*` 完整资源管理与运算符重载 |

### 05. 继承与多态（`inherit` · 5 题）

| 编号 | 题目 | 题型 | 难度 | 主要考点 |
| --- | --- | --- | --- | --- |
| i01 | 图形多态面积 | 函数 | ★★ | 基类指针 `Shape*`、虚函数与 `override` |
| i02 | 抽象员工类与虚析构 | 函数 | ★★★ | 纯虚函数、虚析构与防泄漏 |
| i03 | 构造与析构顺序 | 函数 | ★★★ | 基类/成员/派生类构造与析构次序 |
| i04 | dynamic_cast 向下转型 | 函数 | ★★★ | RTTI 与安全的 `dynamic_cast<Circle*>` |
| i05 | 多态表达式树 | 函数 | ★★★★★ | 抽象 AST、递归求值与虚析构释放 |

### 06. STL 与模板入门（`stl` · 6 题）

| 编号 | 题目 | 题型 | 难度 | 主要考点 |
| --- | --- | --- | --- | --- |
| t01 | vector 去重与查询 | 完整 | ★★ | `vector`、`sort`、`unique`、`erase`、`binary_search` |
| t02 | sort 与 lambda 多关键字排序 | 完整 | ★★ | `std::sort` + lambda 比较器 |
| t03 | map 词频统计 | 完整 | ★★★ | `std::map` + 自定义排序输出 |
| t04 | 泛型迭代器模板 | 函数 | ★★★ | 函数模板同时兼容原生指针与 STL 迭代器 |
| t05 | 类模板栈与异常处理 | 函数 | ★★★★ | `template<class T>` + `std::out_of_range` |
| t06 | 优先队列合并果子 | 完整 | ★★★ | `priority_queue` 小根堆 |

### 07. 智能指针与移动语义（`smart` · 5 题）

| 编号 | 题目 | 题型 | 难度 | 主要考点 |
| --- | --- | --- | --- | --- |
| u01 | unique_ptr 单链表 | 函数 | ★★★ | `std::unique_ptr`、`make_unique`、`std::move` |
| u02 | unique_ptr 任务所有权转移 | 完整 | ★★★ | 容器间独占所有权转移 |
| u03 | shared_ptr 引用计数模拟 | 完整 | ★★★ | `make_shared`、`use_count`、`reset` |
| u04 | weak_ptr 打破循环引用 | 函数 | ★★★★ | `shared_ptr` 子结点 + `weak_ptr` 父结点 + `lock()` |
| u05 | 移动语义 Buffer | 函数 | ★★★★ | 移动构造/赋值、零分配移动、五法则 |

## 命令行与加题

```powershell
python oj.py                     # 启动网页服务（默认 127.0.0.1:8082）
python oj.py list                # 列出全部章节与题目
python oj.py stats               # 查看题库统计与 g++ 版本
python oj.py run m02-new-2d my.cpp -v   # 命令行判题
python oj.py check               # 全量自检
python oj.py check --rebuild     # 重新生成全部测试数据并自检
python oj.py add my-prob --chapter reference --mode function --title "我的新题"
```

### 加题约定（函数题 / memcheck / forbid）

- 使用 `python oj.py add <slug> --chapter <ch> --mode function --title "..."` 创建骨架目录 `problems/<chapter>/<slug>/`。
- **函数题**：在 `harness.cpp` 顶部写预置类型定义（同步填进 `meta.json` 的 `interface` 字段），再 `#include "user.hpp"`，并在 `main()` 中读入数据、调用用户函数并输出结果。可用 `static_assert` 强制函数签名或类属性。
- **内存检查**：在 `harness.cpp` 中把 `#include "memcheck.hpp"` 放在 `#include "user.hpp"` **之前**；在 harness 自身的容器构造完毕后再创建 `memcheck::Scope scope;`；结束前若 `scope.leaked() != 0`，往 `std::cout` 打印 `内存泄漏：还有 N 块内存没有 delete`。
- **规范检查**：在 `meta.json` 的 `forbid` / `require` 数组中填写 `{"pattern": "正则", "message": "中文提示"}`。判题前会自动剥离注释与字符串字面量，避免误伤。
- 编辑完成后运行 `python oj.py check --slug <slug> --rebuild` 生成 10 组测试数据并自动校验规范、样例、`solution.cpp` 与可选 `brute.py`。

## 目录结构

```
cpp-oj-platform/
├── oj.py                 命令行入口（serve / list / stats / run / check / add）
├── start-oj.cmd          双击启动（端口 8082）
├── harness_common/
│   └── memcheck.hpp      全局 new/delete 替换与内存泄漏/混用检测头
├── ojcore/
│   ├── problems.py       题库与章节总结加载、meta 校验
│   ├── judge.py          g++ 编译、RULE 规范检查、进程运行与比对
│   ├── store.py          提交记录与进度（含 %LOCALAPPDATA%\CPP-OJ\ 备份）
│   └── server.py         标准库 HTTP 服务 + JSON API
├── static/               原生前端（半屏响应式 + 深浅色主题 + Markdown/LaTeX）
├── problems/             7 章 43 道题 + 每章 notes.md 知识点总结
└── data/                 本机提交记录、进度与临时目录（可忽略）
```

## 说明与限制

- **单机单用户**：进度保存在 `data/state.json`，并自动备份到 `%LOCALAPPDATA%\CPP-OJ\progress-backup.json`；代码草稿保存在浏览器 `localStorage`（前缀 `cppoj:`）。
- **非安全沙箱**：仅用于运行本人编写或可信代码，虽有时间/内存/输出限制，但不隔离文件系统与网络。
- 断网可用，不依赖任何外部 CDN。

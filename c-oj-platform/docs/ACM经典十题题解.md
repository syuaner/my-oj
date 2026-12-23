# ACM-ICPC 经典入门十题题解

> 对应题库「ACM 经典」章节（a01–a10）。这些题目是 ACM-ICPC / 在线判题入门阶段最常见的题型，
> 题面为适配本站重新撰写，思路与经典做法一致。
> 建议先自己做到通过，再来看题解；每题都标注了复杂度与易错点。

## 一、这类题的共同点

1. **多组数据，读到文件结束（EOF）**。题面不会先给组数，必须一直读；`scanf` 的返回值是成功读入的变量个数，读到 EOF 时返回 `EOF`（负数），循环自然结束。
2. **输出逐组换行**，不要在组与组之间加空行，也不要在最后多输出一行。
3. **注意数据范围**。和、乘积、平方和、立方和很容易超过 `int`，该用 `long long` 就用。
4. **浮点题统一两位小数**：读入用 `double` + `%lf`，输出用 `%.2f`。
5. **不要在循环里重新声明需要跨组保留的变量**，例如乘积要每组重新初始化为 1。

读取多组数据的标准写法：

```c
while (scanf("%d %d", &a, &b) == 2) {
    /* 处理一组 */
}
```

---

## 二、逐题题解

### A01 A+B Problem（多组数据）

**题意**：每行两个整数 $a,b$，读到 EOF，逐行输出 $a+b$。

**思路**：最直接的 EOF 循环。用 `long long` 保存，避免边界相加溢出。

**参考代码**

```c
#include <stdio.h>

int main(void) {
    long long a, b;
    while (scanf("%lld %lld", &a, &b) == 2) {
        printf("%lld\n", a + b);
    }
    return 0;
}
```

**复杂度**：每组 $O(1)$，总计 $O(T)$。

**易错点**：把组数写死；用 `int`；在 `while` 里判断 `!= EOF` 而不是 `== 2`（遇到非法输入会死循环）。

---

### A02 ASCII 码排序

**题意**：每行三个字符，按 ASCII 码升序输出。

**思路**：三个字符两两比较交换。注意 `%c` 不跳过空白，格式串写成 `" %c %c %c"`，开头的空格会跳过换行与行内空格。

**参考代码**

```c
#include <stdio.h>

int main(void) {
    char a, b, c, t;
    while (scanf(" %c %c %c", &a, &b, &c) == 3) {
        if (a > b) { t = a; a = b; b = t; }
        if (a > c) { t = a; a = c; c = t; }
        if (b > c) { t = b; b = c; c = t; }
        printf("%c %c %c\n", a, b, c);
    }
    return 0;
}
```

**复杂度**：每组 $O(1)$。

**易错点**：漏掉格式串前的空格，导致把换行当成字符读入；忘记输出字符之间的空格。

---

### A03 计算两点间的距离

**题意**：多组坐标，求欧氏距离，保留两位小数。

**思路**：直接用距离公式

$$\sqrt{(x_1-x_2)^2+(y_1-y_2)^2}$$

读入用 `double`，输出 `%.2f`。

**参考代码**

```c
#include <stdio.h>
#include <math.h>

int main(void) {
    double x1, y1, x2, y2;
    while (scanf("%lf %lf %lf %lf", &x1, &y1, &x2, &y2) == 4) {
        double dx = x1 - x2, dy = y1 - y2;
        printf("%.2f\n", sqrt(dx * dx + dy * dy));
    }
    return 0;
}
```

**复杂度**：每组 $O(1)$。

**易错点**：用 `%f` 读 `double`；坐标差用 `int` 截断；忘记 `#include <math.h>`（部分编译器需要链接 `-lm`，本站已自动加）。

---

### A04 奇数的乘积

**题意**：每组先读 $n$，再读 $n$ 个整数，求所有奇数的乘积；没有奇数输出 1。

**思路**：乘积初始化为 1，遍历时用 `x % 2 != 0` 判断奇数（负数同样适用）。每组重新初始化乘积。

**参考代码**

```c
#include <stdio.h>

int main(void) {
    int n;
    while (scanf("%d", &n) == 1) {
        long long product = 1;
        for (int i = 0; i < n; i++) {
            int x;
            if (scanf("%d", &x) != 1) return 0;
            if (x % 2 != 0) product *= x;
        }
        printf("%lld\n", product);
    }
    return 0;
}
```

**复杂度**：每组 $O(n)$。

**易错点**：把乘积初始化成 0，导致结果永远是 0；用 `x % 2 == 1` 漏掉负奇数；忘记 `long long`。

---

### A05 平方和与立方和

**题意**：区间 $[m,n]$ 内偶数的平方和、奇数的立方和；$m>n$ 时需要交换。

**思路**：先规范化区间，再遍历。乘法前用 `1LL` 提升为 64 位，避免 `int` 溢出。

**参考代码**

```c
#include <stdio.h>

int main(void) {
    int m, n;
    while (scanf("%d %d", &m, &n) == 2) {
        if (m > n) { int t = m; m = n; n = t; }
        long long even = 0, odd = 0;
        for (int i = m; i <= n; i++) {
            if (i % 2 == 0) even += 1LL * i * i;
            else            odd  += 1LL * i * i * i;
        }
        printf("%lld %lld\n", even, odd);
    }
    return 0;
}
```

**复杂度**：每组 $O(n-m+1)$。

**易错点**：忘记 `m > n` 时交换；`i * i * i` 用 `int` 计算后再赋值给 `long long`，中间已经溢出。

---

### A06 数值统计

**题意**：多组数据，每组先读 $n$，$n=0$ 结束；统计负数、零、正数的个数。

**思路**：`while (scanf("%d", &n) == 1 && n != 0)`，组内三个计数器。

**参考代码**

```c
#include <stdio.h>

int main(void) {
    int n;
    while (scanf("%d", &n) == 1 && n != 0) {
        int neg = 0, zero = 0, pos = 0;
        for (int i = 0; i < n; i++) {
            int x;
            if (scanf("%d", &x) != 1) return 0;
            if (x < 0) neg++;
            else if (x == 0) zero++;
            else pos++;
        }
        printf("%d %d %d\n", neg, zero, pos);
    }
    return 0;
}
```

**复杂度**：每组 $O(n)$。

**易错点**：把结束标记 `0` 当成一组数据处理；输出顺序写成「负、正、零」；忘记 `n=0` 直接退出。

---

### A07 数列的和

**题意**：给定 $n,m$，数列首项为 $n$，之后每项是前一项的平方根，求前 $m$ 项之和。

**思路**：循环 $m$ 次，每次先累加当前项，再开方。用 `double`，输出两位小数。

**参考代码**

```c
#include <stdio.h>
#include <math.h>

int main(void) {
    double n;
    int m;
    while (scanf("%lf %d", &n, &m) == 2) {
        double sum = 0, x = n;
        for (int i = 0; i < m; i++) {
            sum += x;
            x = sqrt(x);
        }
        printf("%.2f\n", sum);
    }
    return 0;
}
```

**复杂度**：每组 $O(m)$。

**易错点**：先开方再累加，导致少加了首项；`sum` 没初始化为 0；用 `float` 导致精度不够。

---

### A08 素数判定

**题意**：对区间 $[x,y]$ 内每个整数 $n$，判断 $n^2+n+41$ 是否都为素数；全是输出 `OK`，否则 `Sorry`。

**思路**：写一个试除判素函数，从 $2$ 试到 $\sqrt{v}$。这个多项式在 $n=0\ldots39$ 时全为素数，但 $n=40$ 时等于 $41^2$，是经典反例。

**参考代码**

```c
#include <stdio.h>

static int is_prime(long long v) {
    if (v < 2) return 0;
    if (v % 2 == 0) return v == 2;
    for (long long d = 3; d * d <= v; d += 2)
        if (v % d == 0) return 0;
    return 1;
}

int main(void) {
    int x, y;
    while (scanf("%d %d", &x, &y) == 2) {
        int ok = 1;
        for (int n = x; n <= y && ok; n++) {
            long long v = 1LL * n * n + n + 41;
            if (!is_prime(v)) ok = 0;
        }
        puts(ok ? "OK" : "Sorry");
    }
    return 0;
}
```

**复杂度**：每组 $O((y-x+1)\sqrt{V})$，其中 $V$ 为表达式的值。

**易错点**：循环条件写成 `d * d < v`，漏判完全平方数；把 1 当成素数；输出大小写写错（必须是 `OK` / `Sorry`）。

---

### A09 偶数求和

**题意**：数列 $2,4,\ldots,2n$，每 $m$ 个一组，输出各组平均值。

**思路**：第 $i$ 项为 $2i$。按组遍历，最后一组右端点取 $\min(n, start+m-1)$，平均值用整数除法。

**参考代码**

```c
#include <stdio.h>

int main(void) {
    int n, m;
    while (scanf("%d %d", &n, &m) == 2) {
        int first = 1;
        for (int start = 1; start <= n; start += m) {
            int end = start + m - 1;
            if (end > n) end = n;
            int count = end - start + 1;
            int sum = 0;
            for (int i = start; i <= end; i++) sum += 2 * i;
            printf("%s%d", first ? "" : " ", sum / count);
            first = 0;
        }
        putchar('\n');
    }
    return 0;
}
```

**复杂度**：每组 $O(n)$。

**易错点**：最后一组按 $m$ 个求平均（实际不足 $m$ 个）；行末多输出空格（本站逐词比对通常不敏感，但建议规范）；忘记 `m > n` 时只有一组。

---

### A10 字符串统计

**题意**：每行一个不含空格的字符串，统计数字字符个数。

**思路**：`fgets` 读整行，逐字符判断 `isdigit`。行末的换行符不计入。

**参考代码**

```c
#include <stdio.h>
#include <ctype.h>

int main(void) {
    char buf[1005];
    while (fgets(buf, sizeof buf, stdin) != NULL) {
        int count = 0;
        for (const char *p = buf; *p != '\0' && *p != '\n' && *p != '\r'; p++)
            if (isdigit((unsigned char)*p)) count++;
        printf("%d\n", count);
    }
    return 0;
}
```

**复杂度**：每行 $O(L)$。

**易错点**：用 `scanf("%s")` 遇到空格就停；把换行符也算进长度；忘记 `(unsigned char)` 转换（本题字符都是 ASCII，影响较小，但这是好习惯）。

---

## 三、提交前自查清单

- [ ] 多组数据是否读到 EOF？组数不固定时不能写死循环次数。
- [ ] 每组使用的累加/乘积变量是否在组内重新初始化？
- [ ] 和、乘积、平方、立方是否用了 `long long`？
- [ ] 浮点输出是否为两位小数，读入是否用了 `%lf`？
- [ ] 输出的大小写、空格、换行是否与题面完全一致？
- [ ] 是否处理了 $m>n$、$n=0$、最后一组不足 $m$ 个这类边界？

## 四、题目索引

| 编号 | 题目 | 核心考点 | 难度 |
| --- | --- | --- | --- |
| a01 | A+B Problem（多组数据） | EOF 循环 | ★ |
| a02 | ASCII 码排序 | 字符比较与交换 | ★ |
| a03 | 计算两点间的距离 | 浮点与 `sqrt` | ★ |
| a04 | 奇数的乘积 | 循环、`long long` | ★★ |
| a05 | 平方和与立方和 | 区间遍历、溢出 | ★★ |
| a06 | 数值统计 | 计数、结束标记 | ★ |
| a07 | 数列的和 | 浮点迭代 | ★★ |
| a08 | 素数判定 | 试除法、表达式 | ★★ |
| a09 | 偶数求和 | 分组与平均值 | ★★ |
| a10 | 字符串统计 | 整行读入、字符分类 | ★ |

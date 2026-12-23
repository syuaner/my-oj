#include <stdio.h>
#include <stdlib.h>

static int cmp(const void *pa, const void *pb) {
    int a = *(const int *)pa;
    int b = *(const int *)pb;
    int aa = a < 0 ? -a : a;
    int ab = b < 0 ? -b : b;
    if (aa != ab) return ab - aa;
    return b - a;
}

int main(void) {
    int n;
    while (scanf("%d", &n) == 1 && n != 0) {
        int a[105];
        for (int i = 0; i < n; i++) scanf("%d", &a[i]);
        qsort(a, (size_t)n, sizeof(int), cmp);
        for (int i = 0; i < n; i++) {
            printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
        }
    }
    return 0;
}

#include <stdio.h>

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static int a[1005];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    long long sum = 0;
    int max_v = *a, min_v = *a;
    for (const int *p = a; p < a + n; p++) {
        sum += *p;
        if (*p > max_v) max_v = *p;
        if (*p < min_v) min_v = *p;
    }
    printf("%lld %d %d\n", sum, max_v, min_v);
    return 0;
}

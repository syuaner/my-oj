#include <stdio.h>

int lower_bound_index(const int *a, int n, int x) {
    const int *lo = a;
    const int *hi = a + n;
    while (lo < hi) {
        const int *mid = lo + (hi - lo) / 2;
        if (*mid < x) lo = mid + 1;
        else hi = mid;
    }
    if (lo < a + n && *lo == x) return (int)(lo - a);
    return -1;
}

int main(void) {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    static int a[20005];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    for (int i = 0; i < q; i++) {
        int x;
        if (scanf("%d", &x) != 1) return 0;
        printf("%d\n", lower_bound_index(a, n, x));
    }
    return 0;
}

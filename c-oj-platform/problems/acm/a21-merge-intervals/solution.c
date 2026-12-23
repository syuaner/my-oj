#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long l, r;
} Interval;

static int cmp(const void *pa, const void *pb) {
    const Interval *a = (const Interval *)pa;
    const Interval *b = (const Interval *)pb;
    if (a->l != b->l) return (a->l < b->l) ? -1 : 1;
    if (a->r != b->r) return (a->r < b->r) ? -1 : 1;
    return 0;
}

int main(void) {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    for (int tc = 1; tc <= T; tc++) {
        int n;
        if (scanf("%d", &n) != 1) return 0;
        Interval *a = malloc(sizeof(Interval) * (size_t)n);
        if (a == NULL) return 0;
        for (int i = 0; i < n; i++) {
            scanf("%lld %lld", &a[i].l, &a[i].r);
        }
        qsort(a, (size_t)n, sizeof(Interval), cmp);

        long long count = 0, total = 0;
        long long cur_l = a[0].l, cur_r = a[0].r;
        for (int i = 1; i < n; i++) {
            if (a[i].l <= cur_r) {
                if (a[i].r > cur_r) cur_r = a[i].r;
            } else {
                count++;
                total += cur_r - cur_l;
                cur_l = a[i].l;
                cur_r = a[i].r;
            }
        }
        count++;
        total += cur_r - cur_l;
        printf("Case %d: %lld %lld\n", tc, count, total);
        free(a);
    }
    return 0;
}

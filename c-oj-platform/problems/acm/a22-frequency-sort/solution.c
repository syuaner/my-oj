#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long val;
    int cnt;
} Item;

static int cmp_long(const void *pa, const void *pb) {
    long long a = *(const long long *)pa;
    long long b = *(const long long *)pb;
    return (a > b) - (a < b);
}

static int cmp_item(const void *pa, const void *pb) {
    const Item *a = (const Item *)pa;
    const Item *b = (const Item *)pb;
    if (a->cnt != b->cnt) return b->cnt - a->cnt;
    return (a->val > b->val) - (a->val < b->val);
}

int main(void) {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    while (T--) {
        int n;
        if (scanf("%d", &n) != 1) return 0;
        long long *a = malloc(sizeof(long long) * (size_t)n);
        Item *items = malloc(sizeof(Item) * (size_t)n);
        if (a == NULL || items == NULL) return 0;
        for (int i = 0; i < n; i++) scanf("%lld", &a[i]);
        qsort(a, (size_t)n, sizeof(long long), cmp_long);

        int m = 0;
        for (int i = 0; i < n; i++) {
            if (i == 0 || a[i] != a[i - 1]) {
                items[m].val = a[i];
                items[m].cnt = 1;
                m++;
            } else {
                items[m - 1].cnt++;
            }
        }
        qsort(items, (size_t)m, sizeof(Item), cmp_item);
        for (int i = 0; i < m; i++) {
            printf("%lld%c", items[i].val, i + 1 == m ? '\n' : ' ');
        }
        free(a);
        free(items);
    }
    return 0;
}

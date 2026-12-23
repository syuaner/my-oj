#include <stdio.h>
#include <limits.h>

int main(void) {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    for (int tc = 1; tc <= T; tc++) {
        int n;
        if (scanf("%d", &n) != 1) return 0;
        long long cur = 0, best = LLONG_MIN;
        int start = 1, best_l = 1, best_r = 1;
        for (int i = 1; i <= n; i++) {
            long long x;
            if (scanf("%lld", &x) != 1) return 0;
            if (cur < 0) {
                cur = x;
                start = i;
            } else {
                cur += x;
            }
            if (cur > best) {
                best = cur;
                best_l = start;
                best_r = i;
            }
        }
        printf("Case %d: %lld %d %d\n", tc, best, best_l, best_r);
    }
    return 0;
}

#include <stdio.h>

int main(void) {
    int m, n;
    while (scanf("%d %d", &m, &n) == 2) {
        if (m > n) {
            int t = m;
            m = n;
            n = t;
        }
        long long even_sum = 0, odd_sum = 0;
        for (int i = m; i <= n; i++) {
            if (i % 2 == 0) {
                even_sum += 1LL * i * i;
            } else {
                odd_sum += 1LL * i * i * i;
            }
        }
        printf("%lld %lld\n", even_sum, odd_sum);
    }
    return 0;
}

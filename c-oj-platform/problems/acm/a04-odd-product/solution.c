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

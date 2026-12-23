#include <stdio.h>

int main(void) {
    long long f[40];
    f[1] = 2;
    for (int i = 2; i <= 35; i++) {
        f[i] = 3 * f[i - 1] + 2;
    }
    int n;
    while (scanf("%d", &n) == 1) {
        printf("%lld\n", f[n]);
    }
    return 0;
}

#include <stdio.h>

int main(void) {
    long long d[25];
    d[1] = 0;
    d[2] = 1;
    for (int i = 3; i <= 20; i++) {
        d[i] = (long long)(i - 1) * (d[i - 1] + d[i - 2]);
    }
    int n;
    while (scanf("%d", &n) == 1) {
        printf("%lld\n", d[n]);
    }
    return 0;
}

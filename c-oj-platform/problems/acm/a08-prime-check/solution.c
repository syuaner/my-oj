#include <stdio.h>

static int is_prime(long long v) {
    if (v < 2) return 0;
    if (v % 2 == 0) return v == 2;
    for (long long d = 3; d * d <= v; d += 2) {
        if (v % d == 0) return 0;
    }
    return 1;
}

int main(void) {
    int x, y;
    while (scanf("%d %d", &x, &y) == 2) {
        int ok = 1;
        for (int n = x; n <= y; n++) {
            long long v = 1LL * n * n + n + 41;
            if (!is_prime(v)) {
                ok = 0;
                break;
            }
        }
        puts(ok ? "OK" : "Sorry");
    }
    return 0;
}

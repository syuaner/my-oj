#include <stdio.h>

int main(void) {
    int a, b;
    while (scanf("%d %d", &a, &b) == 2) {
        if (a == 0 && b == 0) break;
        long long base = a % 1000;
        long long result = 1;
        int exp = b;
        while (exp > 0) {
            if (exp & 1) result = result * base % 1000;
            base = base * base % 1000;
            exp >>= 1;
        }
        printf("%lld\n", result);
    }
    return 0;
}

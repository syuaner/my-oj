#include <stdio.h>

int main(void) {
    long long n;
    int r;
    while (scanf("%lld %d", &n, &r) == 2) {
        const char digits[] = "0123456789ABCDEF";
        char buf[80];
        int len = 0;
        int negative = n < 0;
        unsigned long long v = negative ? (unsigned long long)(-n) : (unsigned long long)n;
        if (v == 0) {
            buf[len++] = '0';
        }
        while (v > 0) {
            buf[len++] = digits[v % (unsigned long long)r];
            v /= (unsigned long long)r;
        }
        if (negative) putchar('-');
        for (int i = len - 1; i >= 0; i--) putchar(buf[i]);
        putchar('\n');
    }
    return 0;
}

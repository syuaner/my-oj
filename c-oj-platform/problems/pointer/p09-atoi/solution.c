#include <stdio.h>

int my_atoi(const char *s) {
    int sign = 1;
    if (*s == '+' || *s == '-') {
        if (*s == '-') sign = -1;
        s++;
    }
    long long val = 0;
    while (*s >= '0' && *s <= '9') {
        val = val * 10 + (*s - '0');
        s++;
    }
    return (int)(sign * val);
}

int main(void) {
    char buf[32];
    if (scanf("%31s", buf) != 1) return 0;
    printf("%d\n", my_atoi(buf));
    return 0;
}

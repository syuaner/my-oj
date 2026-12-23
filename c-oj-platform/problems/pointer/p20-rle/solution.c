#include <stdio.h>

int main(void) {
    static char buf[100005];
    if (scanf("%100000s", buf) != 1) return 0;
    const char *p = buf;
    while (*p != '\0') {
        const char *start = p;
        while (*p != '\0' && *p == *start) p++;
        printf("%c%d", *start, (int)(p - start));
    }
    putchar('\n');
    return 0;
}

#include <stdio.h>

int main(void) {
    char buf[10005];
    if (fgets(buf, sizeof buf, stdin) == NULL) return 0;

    int count = 0;
    const char *p = buf;
    while (*p != '\0' && *p != '\n') {
        if (*p != ' ') {
            count++;
            while (*p != '\0' && *p != '\n' && *p != ' ') p++;
        } else {
            p++;
        }
    }
    printf("%d\n", count);

    p = buf;
    while (*p != '\0' && *p != '\n') {
        if (*p != ' ') {
            const char *start = p;
            while (*p != '\0' && *p != '\n' && *p != ' ') p++;
            fwrite(start, 1, (size_t)(p - start), stdout);
            putchar('\n');
        } else {
            p++;
        }
    }
    return 0;
}

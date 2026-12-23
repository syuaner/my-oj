#include <stdio.h>

size_t my_strlen(const char *s) {
    const char *p = s;
    while (*p != '\0') p++;
    return (size_t)(p - s);
}

int main(void) {
    char buf[5005];
    if (fgets(buf, sizeof buf, stdin) == NULL) return 0;
    size_t len = my_strlen(buf);
    if (len > 0 && buf[len - 1] == '\n') len--;
    printf("%zu\n", len);
    return 0;
}

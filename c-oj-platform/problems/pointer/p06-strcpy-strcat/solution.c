#include <stdio.h>

char *my_strcpy(char *dst, const char *src) {
    char *start = dst;
    while ((*dst++ = *src++) != '\0') {
        /* 空循环 */
    }
    return start;
}

char *my_strcat(char *dst, const char *src) {
    char *p = dst;
    while (*p != '\0') p++;
    while ((*p++ = *src++) != '\0') {
        /* 空循环 */
    }
    return dst;
}

size_t my_strlen(const char *s) {
    const char *p = s;
    while (*p != '\0') p++;
    return (size_t)(p - s);
}

int main(void) {
    char s[105], t[105], buf[256];
    if (scanf("%100s %100s", s, t) != 2) return 0;
    my_strcpy(buf, s);
    printf("%s\n", buf);
    my_strcat(buf, t);
    printf("%s\n", buf);
    printf("%zu\n", my_strlen(buf));
    return 0;
}

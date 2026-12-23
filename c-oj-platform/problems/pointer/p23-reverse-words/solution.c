#include <stdio.h>
#include <string.h>

void reverse_range(char *left, char *right) {
    right--;
    while (left < right) {
        char t = *left;
        *left = *right;
        *right = t;
        left++;
        right--;
    }
}

int main(void) {
    static char buf[10005];
    if (fgets(buf, sizeof buf, stdin) == NULL) return 0;
    size_t len = strlen(buf);
    if (len > 0 && buf[len - 1] == '\n') {
        buf[--len] = '\0';
    }
    reverse_range(buf, buf + len);

    char *p = buf;
    while (*p != '\0') {
        char *start = p;
        while (*p != '\0' && *p != ' ') p++;
        reverse_range(start, p);
        if (*p == ' ') p++;
    }
    printf("%s\n", buf);
    return 0;
}

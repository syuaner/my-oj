#include <stdio.h>

int main(void) {
    char buf[10005];
    if (fgets(buf, sizeof buf, stdin) == NULL) return 0;

    const char *p = buf;
    const char *best_start = buf;
    int best_len = 0;
    while (*p != '\0' && *p != '\n') {
        if (*p != ' ') {
            const char *start = p;
            while (*p != '\0' && *p != '\n' && *p != ' ') p++;
            int len = (int)(p - start);
            if (len > best_len) {
                best_len = len;
                best_start = start;
            }
        } else {
            p++;
        }
    }
    fwrite(best_start, 1, (size_t)best_len, stdout);
    printf(" %d\n", best_len);
    return 0;
}

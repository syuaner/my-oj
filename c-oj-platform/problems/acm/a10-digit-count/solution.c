#include <stdio.h>
#include <ctype.h>

int main(void) {
    char buf[1005];
    while (fgets(buf, sizeof buf, stdin) != NULL) {
        int count = 0;
        for (const char *p = buf; *p != '\0' && *p != '\n' && *p != '\r'; p++) {
            if (isdigit((unsigned char)*p)) count++;
        }
        printf("%d\n", count);
    }
    return 0;
}

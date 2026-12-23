#include <stdio.h>
#include <ctype.h>

int main(void) {
    char buf[10005];
    if (fgets(buf, sizeof buf, stdin) == NULL) return 0;

    int letters = 0, digits = 0, spaces = 0, others = 0;
    for (const char *p = buf; *p != '\0' && *p != '\n'; p++) {
        unsigned char c = (unsigned char)*p;
        if (isalpha(c)) letters++;
        else if (isdigit(c)) digits++;
        else if (c == ' ') spaces++;
        else others++;
    }
    printf("%d %d %d %d\n", letters, digits, spaces, others);
    return 0;
}

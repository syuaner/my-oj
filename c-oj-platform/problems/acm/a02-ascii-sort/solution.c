#include <stdio.h>

static void swap_char(char *x, char *y) {
    char t = *x;
    *x = *y;
    *y = t;
}

int main(void) {
    char a, b, c;
    while (scanf(" %c %c %c", &a, &b, &c) == 3) {
        if (a > b) swap_char(&a, &b);
        if (a > c) swap_char(&a, &c);
        if (b > c) swap_char(&b, &c);
        printf("%c %c %c\n", a, b, c);
    }
    return 0;
}

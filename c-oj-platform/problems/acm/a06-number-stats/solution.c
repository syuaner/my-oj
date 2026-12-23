#include <stdio.h>

int main(void) {
    int n;
    while (scanf("%d", &n) == 1 && n != 0) {
        int neg = 0, zero = 0, pos = 0;
        for (int i = 0; i < n; i++) {
            int x;
            if (scanf("%d", &x) != 1) return 0;
            if (x < 0) neg++;
            else if (x == 0) zero++;
            else pos++;
        }
        printf("%d %d %d\n", neg, zero, pos);
    }
    return 0;
}

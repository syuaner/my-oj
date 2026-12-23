#include <stdio.h>

int main(void) {
    int n;
    while (scanf("%d", &n) == 1) {
        int a[31][31] = {0};
        for (int i = 0; i < n; i++) {
            a[i][0] = 1;
            a[i][i] = 1;
            for (int j = 1; j < i; j++) {
                a[i][j] = a[i - 1][j - 1] + a[i - 1][j];
            }
        }
        for (int i = 0; i < n; i++) {
            for (int j = 0; j <= i; j++) {
                printf("%d%c", a[i][j], j == i ? '\n' : ' ');
            }
        }
    }
    return 0;
}

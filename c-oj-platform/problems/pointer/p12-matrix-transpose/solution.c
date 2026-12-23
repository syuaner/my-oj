#include <stdio.h>

int main(void) {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    static int a[205][205];
    int (*p)[205] = a;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            scanf("%d", &p[i][j]);
        }
    }
    for (int j = 0; j < m; j++) {
        for (int i = 0; i < n; i++) {
            printf("%d%c", p[i][j], i + 1 == n ? '\n' : ' ');
        }
    }
    return 0;
}

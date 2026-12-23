#include <stdio.h>

int main(void) {
    int n, m;
    while (scanf("%d %d", &n, &m) == 2) {
        int first = 1;
        for (int start = 1; start <= n; start += m) {
            int end = start + m - 1;
            if (end > n) end = n;
            int count = end - start + 1;
            int sum = 0;
            for (int i = start; i <= end; i++) {
                sum += 2 * i;
            }
            printf("%s%d", first ? "" : " ", sum / count);
            first = 0;
        }
        putchar('\n');
    }
    return 0;
}

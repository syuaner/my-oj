#include <stdio.h>
#include <math.h>

int main(void) {
    double n;
    int m;
    while (scanf("%lf %d", &n, &m) == 2) {
        double sum = 0.0;
        double x = n;
        for (int i = 0; i < m; i++) {
            sum += x;
            x = sqrt(x);
        }
        printf("%.2f\n", sum);
    }
    return 0;
}

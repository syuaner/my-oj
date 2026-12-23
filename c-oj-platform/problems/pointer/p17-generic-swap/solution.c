#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void swap_bytes(void *a, void *b, size_t size) {
    unsigned char *pa = (unsigned char *)a;
    unsigned char *pb = (unsigned char *)b;
    for (size_t i = 0; i < size; i++) {
        unsigned char tmp = pa[i];
        pa[i] = pb[i];
        pb[i] = tmp;
    }
}

int main(void) {
    char type;
    int n;
    if (scanf(" %c %d", &type, &n) != 2) return 0;

    static int ints[1005];
    static double doubles[1005];
    if (type == 'i') {
        for (int i = 0; i < n; i++) scanf("%d", &ints[i]);
    } else {
        for (int i = 0; i < n; i++) scanf("%lf", &doubles[i]);
    }

    int i, j;
    if (scanf("%d %d", &i, &j) != 2) return 0;
    i--;
    j--;

    if (type == 'i') {
        swap_bytes(&ints[i], &ints[j], sizeof(int));
        for (int k = 0; k < n; k++) {
            printf("%d%c", ints[k], k + 1 == n ? '\n' : ' ');
        }
    } else {
        swap_bytes(&doubles[i], &doubles[j], sizeof(double));
        for (int k = 0; k < n; k++) {
            printf("%.2f%c", doubles[k], k + 1 == n ? '\n' : ' ');
        }
    }
    return 0;
}

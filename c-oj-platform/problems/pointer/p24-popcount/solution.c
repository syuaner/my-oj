#include <stdio.h>

int popcount_one_byte(unsigned char b) {
    int count = 0;
    while (b != 0) {
        b &= (unsigned char)(b - 1);
        count++;
    }
    return count;
}

int popcount_uint(unsigned int x) {
    const unsigned char *p = (const unsigned char *)&x;
    int total = 0;
    for (size_t i = 0; i < sizeof x; i++) {
        total += popcount_one_byte(p[i]);
    }
    return total;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    for (int i = 0; i < n; i++) {
        unsigned int x;
        if (scanf("%u", &x) != 1) return 0;
        printf("%d\n", popcount_uint(x));
    }
    return 0;
}

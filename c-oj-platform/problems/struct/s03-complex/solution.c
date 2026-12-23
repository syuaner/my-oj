#include <stdio.h>

typedef struct {
    int re;
    int im;
} Complex;

Complex add(Complex x, Complex y) {
    Complex z = {x.re + y.re, x.im + y.im};
    return z;
}

Complex sub(Complex x, Complex y) {
    Complex z = {x.re - y.re, x.im - y.im};
    return z;
}

Complex mul(Complex x, Complex y) {
    Complex z;
    z.re = x.re * y.re - x.im * y.im;
    z.im = x.re * y.im + x.im * y.re;
    return z;
}

void print_complex(Complex z) {
    if (z.im == 0) {
        printf("%d\n", z.re);
        return;
    }
    int abs_im = z.im > 0 ? z.im : -z.im;
    printf("%d%c%di\n", z.re, z.im > 0 ? '+' : '-', abs_im);
}

int main(void) {
    int a, b, c, d;
    char op;
    if (scanf("%d %d %d %d %c", &a, &b, &c, &d, &op) != 5) return 0;
    Complex x = {a, b}, y = {c, d}, r;
    switch (op) {
        case '+': r = add(x, y); break;
        case '-': r = sub(x, y); break;
        case '*': r = mul(x, y); break;
        default: return 0;
    }
    print_complex(r);
    return 0;
}

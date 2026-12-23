#include <stdio.h>

typedef long long (*BinOp)(long long, long long);

static long long op_add(long long a, long long b) { return a + b; }
static long long op_sub(long long a, long long b) { return a - b; }
static long long op_mul(long long a, long long b) { return a * b; }
static long long op_div(long long a, long long b) { return a / b; }
static long long op_mod(long long a, long long b) { return a % b; }

typedef struct {
    char symbol;
    BinOp fn;
} Entry;

static const Entry table[] = {
    {'+', op_add},
    {'-', op_sub},
    {'*', op_mul},
    {'/', op_div},
    {'%', op_mod},
};

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    for (int i = 0; i < n; i++) {
        long long a, b;
        char op;
        if (scanf("%lld %c %lld", &a, &op, &b) != 3) return 0;
        long long result = 0;
        int found = 0;
        for (size_t k = 0; k < sizeof(table) / sizeof(table[0]); k++) {
            if (table[k].symbol == op) {
                result = table[k].fn(a, b);
                found = 1;
                break;
            }
        }
        if (found) printf("%lld\n", result);
    }
    return 0;
}

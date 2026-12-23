#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[20];
    int price;
    int qty;
} Item;

typedef struct {
    int id;
    Item items[50];
    int count;
    int payable;
} Order;

int cmp(const void *pa, const void *pb) {
    const Order *a = (const Order *)pa;
    const Order *b = (const Order *)pb;
    if (a->payable != b->payable) return b->payable - a->payable;
    return a->id - b->id;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static Order orders[1005];
    for (int i = 0; i < n; i++) {
        if (scanf("%d %d", &orders[i].id, &orders[i].count) != 2) return 0;
        int total = 0;
        for (int j = 0; j < orders[i].count; j++) {
            if (scanf("%19s %d %d", orders[i].items[j].name,
                      &orders[i].items[j].price, &orders[i].items[j].qty) != 3) return 0;
            total += orders[i].items[j].price * orders[i].items[j].qty;
        }
        int cut = 0;
        if (total >= 500) cut = 50;
        else if (total >= 200) cut = 20;
        orders[i].payable = total - cut;
    }
    qsort(orders, (size_t)n, sizeof(Order), cmp);
    for (int i = 0; i < n; i++) {
        printf("%d %d\n", orders[i].id, orders[i].payable);
    }
    return 0;
}

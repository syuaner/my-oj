#include <stdio.h>

typedef struct {
    int year;
    int month;
    int day;
} Date;

int is_leap(int y) {
    return (y % 4 == 0 && y % 100 != 0) || (y % 400 == 0);
}

int days_in_month(int y, int m) {
    static const int table[13] = {0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    if (m == 2 && is_leap(y)) return 29;
    return table[m];
}

int to_days(Date dt) {
    int total = 0;
    for (int y = 1900; y < dt.year; y++) {
        total += is_leap(y) ? 366 : 365;
    }
    for (int m = 1; m < dt.month; m++) {
        total += days_in_month(dt.year, m);
    }
    total += dt.day - 1;
    return total;
}

int main(void) {
    Date a, b;
    if (scanf("%d %d %d %d %d %d", &a.year, &a.month, &a.day,
              &b.year, &b.month, &b.day) != 6) return 0;
    int diff = to_days(a) - to_days(b);
    if (diff < 0) diff = -diff;
    printf("%d\n", diff);
    return 0;
}

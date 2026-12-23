#include <stdio.h>

typedef struct {
    long long days;
    int hour;
    int minute;
    int second;
} Time;

Time add_seconds(Time t, long long k) {
    long long total = t.days * 86400LL + t.hour * 3600LL + t.minute * 60LL + t.second + k;
    Time r;
    r.days = total / 86400LL;
    total %= 86400LL;
    r.hour = (int)(total / 3600);
    total %= 3600;
    r.minute = (int)(total / 60);
    r.second = (int)(total % 60);
    return r;
}

int main(void) {
    int h, m, s;
    long long k;
    if (scanf("%d %d %d %lld", &h, &m, &s, &k) != 4) return 0;
    Time t = {0, h, m, s};
    Time r = add_seconds(t, k);
    printf("%lld %02d:%02d:%02d\n", r.days, r.hour, r.minute, r.second);
    return 0;
}

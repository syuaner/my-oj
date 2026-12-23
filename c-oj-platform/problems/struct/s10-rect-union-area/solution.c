#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int x1, y1, x2, y2;
} Rect;

int cmp_int(const void *pa, const void *pb) {
    int a = *(const int *)pa;
    int b = *(const int *)pb;
    return (a > b) - (a < b);
}

int unique_sorted(int *arr, int n) {
    qsort(arr, (size_t)n, sizeof(int), cmp_int);
    int k = 0;
    for (int i = 0; i < n; i++) {
        if (k == 0 || arr[i] != arr[k - 1]) arr[k++] = arr[i];
    }
    return k;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static Rect rects[105];
    static int xs[210], ys[210];
    for (int i = 0; i < n; i++) {
        if (scanf("%d %d %d %d", &rects[i].x1, &rects[i].y1,
                  &rects[i].x2, &rects[i].y2) != 4) return 0;
        xs[2 * i] = rects[i].x1;
        xs[2 * i + 1] = rects[i].x2;
        ys[2 * i] = rects[i].y1;
        ys[2 * i + 1] = rects[i].y2;
    }
    int nx = unique_sorted(xs, 2 * n);
    int ny = unique_sorted(ys, 2 * n);
    long long area = 0;
    for (int i = 0; i + 1 < nx; i++) {
        for (int j = 0; j + 1 < ny; j++) {
            int cx = xs[i], cy = ys[j];
            for (int k = 0; k < n; k++) {
                if (rects[k].x1 <= cx && cx < rects[k].x2 &&
                    rects[k].y1 <= cy && cy < rects[k].y2) {
                    area += (long long)(xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j]);
                    break;
                }
            }
        }
    }
    printf("%lld\n", area);
    return 0;
}

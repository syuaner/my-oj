#include <stdio.h>

void swap(int *a, int *b) {
    int t = *a;
    *a = *b;
    *b = t;
}

void quick_sort(int *left, int *right) {
    if (right - left <= 1) return;
    int *i = left;
    int *j = right - 1;
    int pivot = *(left + (right - left) / 2);
    while (i <= j) {
        while (*i < pivot) i++;
        while (*j > pivot) j--;
        if (i <= j) {
            swap(i, j);
            i++;
            j--;
        }
    }
    quick_sort(left, j + 1);
    quick_sort(i, right);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static int a[20005];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    quick_sort(a, a + n);
    for (int i = 0; i < n; i++) {
        printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
    }
    return 0;
}

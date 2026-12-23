#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[12];
    int cls;
    int score;
} Student;

int cmp(const void *pa, const void *pb) {
    const Student *a = (const Student *)pa;
    const Student *b = (const Student *)pb;
    if (a->cls != b->cls) return a->cls - b->cls;
    if (a->score != b->score) return b->score - a->score;
    return strcmp(a->name, b->name);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Student *arr = malloc(sizeof(Student) * (size_t)n);
    if (arr == NULL) return 0;
    for (int i = 0; i < n; i++) {
        if (scanf("%11s %d %d", arr[i].name, &arr[i].cls, &arr[i].score) != 3) {
            free(arr);
            return 0;
        }
    }
    qsort(arr, (size_t)n, sizeof(Student), cmp);
    for (int i = 0; i < n; i++) {
        printf("%d %s %d\n", arr[i].cls, arr[i].name, arr[i].score);
    }
    free(arr);
    return 0;
}

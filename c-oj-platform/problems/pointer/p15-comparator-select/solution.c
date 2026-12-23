#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[12];
    int score;
    int age;
} Student;

int cmp_score(const void *pa, const void *pb) {
    const Student *a = (const Student *)pa;
    const Student *b = (const Student *)pb;
    if (a->score != b->score) return b->score - a->score;
    return strcmp(a->name, b->name);
}

int cmp_age(const void *pa, const void *pb) {
    const Student *a = (const Student *)pa;
    const Student *b = (const Student *)pb;
    if (a->age != b->age) return a->age - b->age;
    return strcmp(a->name, b->name);
}

int cmp_name(const void *pa, const void *pb) {
    const Student *a = (const Student *)pa;
    const Student *b = (const Student *)pb;
    return strcmp(a->name, b->name);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Student *arr = malloc(sizeof(Student) * (size_t)n);
    if (arr == NULL) return 0;
    for (int i = 0; i < n; i++) {
        if (scanf("%11s %d %d", arr[i].name, &arr[i].score, &arr[i].age) != 3) return 0;
    }
    int key;
    if (scanf("%d", &key) != 1) return 0;

    int (*cmp)(const void *, const void *) = cmp_score;
    if (key == 2) cmp = cmp_age;
    else if (key == 3) cmp = cmp_name;

    qsort(arr, (size_t)n, sizeof(Student), cmp);
    for (int i = 0; i < n; i++) {
        printf("%s %d %d\n", arr[i].name, arr[i].score, arr[i].age);
    }
    free(arr);
    return 0;
}

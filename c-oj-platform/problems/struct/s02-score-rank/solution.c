#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char name[16];
    int score;
} Student;

int cmp(const void *pa, const void *pb) {
    const Student *a = (const Student *)pa;
    const Student *b = (const Student *)pb;
    if (a->score != b->score) return b->score - a->score;
    return strcmp(a->name, b->name);
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Student *stu = malloc(sizeof(Student) * (size_t)n);
    if (stu == NULL) return 0;
    for (int i = 0; i < n; i++) {
        scanf("%15s %d", stu[i].name, &stu[i].score);
    }
    qsort(stu, (size_t)n, sizeof(Student), cmp);
    for (int i = 0; i < n; i++) {
        printf("%s %d\n", stu[i].name, stu[i].score);
    }
    free(stu);
    return 0;
}

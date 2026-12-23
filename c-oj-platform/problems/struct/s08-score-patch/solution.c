#include <stdio.h>
#include <string.h>

typedef struct {
    int id;
    char name[20];
    int score;
} Student;

Student *find_student(Student *arr, int n, int id) {
    for (int i = 0; i < n; i++) {
        if (arr[i].id == id) return &arr[i];
    }
    return NULL;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static Student stu[5005];
    for (int i = 0; i < n; i++) {
        if (scanf("%d %19s %d", &stu[i].id, stu[i].name, &stu[i].score) != 3) return 0;
    }
    int m;
    if (scanf("%d", &m) != 1) return 0;
    for (int i = 0; i < m; i++) {
        char op[4];
        if (scanf("%3s", op) != 1) return 0;
        if (op[0] == 'U') {
            int id, x;
            if (scanf("%d %d", &id, &x) != 2) return 0;
            Student *p = find_student(stu, n, id);
            if (p != NULL) p->score = x;
        } else {
            int id;
            if (scanf("%d", &id) != 2 - 1) return 0;
            Student *p = find_student(stu, n, id);
            if (p != NULL) printf("%d\n", p->score);
        }
    }
    long long sum = 0;
    Student *best = &stu[0];
    for (int i = 0; i < n; i++) {
        sum += stu[i].score;
        if (stu[i].score > best->score ||
            (stu[i].score == best->score && stu[i].id < best->id)) {
            best = &stu[i];
        }
    }
    printf("%.2f\n", (double)sum / (double)n);
    printf("%s\n", best->name);
    return 0;
}

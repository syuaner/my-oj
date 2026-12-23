#include <stdio.h>

typedef struct {
    char name[20];
    int total;
} Student;

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;

    Student best;
    best.name[0] = '\0';
    best.total = -1;

    for (int i = 0; i < n; i++) {
        char name[20];
        int a, b, c;
        if (scanf("%19s %d %d %d", name, &a, &b, &c) != 4) return 0;
        Student cur;
        int j = 0;
        while (name[j] != '\0' && j < 19) {
            cur.name[j] = name[j];
            j++;
        }
        cur.name[j] = '\0';
        cur.total = a + b + c;
        if (cur.total > best.total) {
            best = cur;
        }
    }

    printf("%s %d\n", best.name, best.total);
    return 0;
}

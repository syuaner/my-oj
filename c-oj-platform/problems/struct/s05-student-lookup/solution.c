#include <stdio.h>
#include <string.h>

typedef struct {
    int id;
    char name[20];
} Student;

const char *find_name(const Student *arr, int n, int id) {
    for (int i = 0; i < n; i++) {
        if (arr[i].id == id) return arr[i].name;
    }
    return NULL;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    static Student stu[2005];
    for (int i = 0; i < n; i++) {
        if (scanf("%d %19s", &stu[i].id, stu[i].name) != 2) return 0;
    }
    int q;
    if (scanf("%d", &q) != 1) return 0;
    for (int i = 0; i < q; i++) {
        int id;
        if (scanf("%d", &id) != 1) return 0;
        const char *name = find_name(stu, n, id);
        if (name == NULL) {
            printf("NOT FOUND\n");
        } else {
            printf("%s\n", name);
        }
    }
    return 0;
}

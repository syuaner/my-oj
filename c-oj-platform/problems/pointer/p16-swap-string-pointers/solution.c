#include <stdio.h>
#include <stdlib.h>

void swap_ptr(char **a, char **b) {
    char *tmp = *a;
    *a = *b;
    *b = tmp;
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    char **words = malloc(sizeof(char *) * (size_t)n);
    if (words == NULL) return 0;
    for (int i = 0; i < n; i++) {
        words[i] = malloc(24);
        if (words[i] == NULL) return 0;
        if (scanf("%23s", words[i]) != 1) return 0;
    }
    int m;
    if (scanf("%d", &m) != 1) return 0;
    for (int k = 0; k < m; k++) {
        int i, j;
        if (scanf("%d %d", &i, &j) != 2) return 0;
        swap_ptr(&words[i - 1], &words[j - 1]);
    }
    for (int i = 0; i < n; i++) {
        printf("%s\n", words[i]);
    }
    for (int i = 0; i < n; i++) free(words[i]);
    free(words);
    return 0;
}

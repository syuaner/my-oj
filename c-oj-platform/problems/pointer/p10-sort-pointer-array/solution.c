#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int cmp(const void *pa, const void *pb) {
    const char *a = *(char *const *)pa;
    const char *b = *(char *const *)pb;
    return strcmp(a, b);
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
    qsort(words, (size_t)n, sizeof(char *), cmp);
    for (int i = 0; i < n; i++) {
        printf("%s\n", words[i]);
    }
    for (int i = 0; i < n; i++) free(words[i]);
    free(words);
    return 0;
}

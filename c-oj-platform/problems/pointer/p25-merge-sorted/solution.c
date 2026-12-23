#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    static int a[20005], b[20005];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    for (int i = 0; i < m; i++) scanf("%d", &b[i]);

    int *result = malloc(sizeof(int) * (size_t)(n + m));
    if (result == NULL) return 0;
    int *i = a, *j = b, *k = result;
    int *i_end = a + n, *j_end = b + m;
    while (i < i_end && j < j_end) {
        if (*i <= *j) {
            *k++ = *i++;
        } else {
            *k++ = *j++;
        }
    }
    while (i < i_end) *k++ = *i++;
    while (j < j_end) *k++ = *j++;

    for (int t = 0; t < n + m; t++) {
        printf("%d%c", result[t], t + 1 == n + m ? '\n' : ' ');
    }
    free(result);
    return 0;
}

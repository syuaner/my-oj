#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;

    int **mat = malloc(sizeof(int *) * (size_t)n);
    if (mat == NULL) return 0;
    for (int i = 0; i < n; i++) {
        mat[i] = malloc(sizeof(int) * (size_t)m);
        if (mat[i] == NULL) return 0;
        for (int j = 0; j < m; j++) {
            scanf("%d", &mat[i][j]);
        }
    }

    int *row = calloc((size_t)n, sizeof(int));
    int *col = calloc((size_t)m, sizeof(int));
    if (row == NULL || col == NULL) return 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            row[i] += mat[i][j];
            col[j] += mat[i][j];
        }
    }
    for (int i = 0; i < n; i++) {
        printf("%d%c", row[i], i + 1 == n ? '\n' : ' ');
    }
    for (int j = 0; j < m; j++) {
        printf("%d%c", col[j], j + 1 == m ? '\n' : ' ');
    }

    for (int i = 0; i < n; i++) free(mat[i]);
    free(mat);
    free(row);
    free(col);
    return 0;
}

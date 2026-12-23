#include <stdio.h>

int main(void) {
    int n, head;
    if (scanf("%d %d", &n, &head) != 2) return 0;
    static int next[20005];
    for (int i = 0; i < n; i++) {
        int id, nxt;
        if (scanf("%d %d", &id, &nxt) != 2) return 0;
        next[id] = nxt;
    }
    int cur = head;
    int first = 1;
    while (cur != 0) {
        if (!first) putchar(' ');
        printf("%d", cur);
        first = 0;
        cur = next[cur];
    }
    putchar('\n');
    return 0;
}

#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

int main(void) {
    int n, k;
    if (scanf("%d %d", &n, &k) != 2) return 0;
    Node *head = NULL, *tail = NULL;
    for (int i = 1; i <= n; i++) {
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return 0;
        node->val = i;
        node->next = NULL;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            tail = node;
        }
    }
    tail->next = head;  /* 首尾相接 */

    Node *prev = tail;
    Node *cur = head;
    for (int removed = 0; removed < n; removed++) {
        for (int step = 1; step < k; step++) {
            prev = cur;
            cur = cur->next;
        }
        printf("%d%c", cur->val, removed + 1 == n ? '\n' : ' ');
        prev->next = cur->next;
        Node *next = cur->next;
        free(cur);
        cur = next;
    }
    return 0;
}

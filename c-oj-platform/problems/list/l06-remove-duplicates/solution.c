#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

int main(void) {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    Node *head = NULL, *tail = NULL;
    for (int i = 0; i < n; i++) {
        int x;
        if (scanf("%d", &x) != 1) return 0;
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return 0;
        node->val = x;
        node->next = NULL;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            tail = node;
        }
    }

    Node *p = head;
    while (p != NULL && p->next != NULL) {
        if (p->val == p->next->val) {
            Node *dup = p->next;
            p->next = dup->next;
            free(dup);
        } else {
            p = p->next;
        }
    }

    for (Node *q = head; q != NULL; q = q->next) {
        printf("%d%c", q->val, q->next == NULL ? '\n' : ' ');
    }
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}

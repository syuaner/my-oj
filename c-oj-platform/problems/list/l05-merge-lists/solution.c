#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

Node *make_list(int n) {
    Node *head = NULL, *tail = NULL;
    for (int i = 0; i < n; i++) {
        int x;
        if (scanf("%d", &x) != 1) return head;
        Node *node = malloc(sizeof(Node));
        if (node == NULL) return head;
        node->val = x;
        node->next = NULL;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            tail = node;
        }
    }
    return head;
}

Node *merge(Node *a, Node *b) {
    Node dummy;
    dummy.val = 0;
    dummy.next = NULL;
    Node *tail = &dummy;
    while (a != NULL && b != NULL) {
        if (a->val <= b->val) {
            tail->next = a;
            a = a->next;
        } else {
            tail->next = b;
            b = b->next;
        }
        tail = tail->next;
    }
    tail->next = (a != NULL) ? a : b;
    return dummy.next;
}

int main(void) {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    Node *a = make_list(n);
    Node *b = make_list(m);
    Node *head = merge(a, b);
    for (Node *p = head; p != NULL; p = p->next) {
        printf("%d%c", p->val, p->next == NULL ? '\n' : ' ');
    }
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}

#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

static Node *head = NULL;
static Node *tail = NULL;
static int size = 0;

Node *find_node(int x) {
    for (Node *p = head; p != NULL; p = p->next) {
        if (p->val == x) return p;
    }
    return NULL;
}

void insert_after(Node *p, int y) {
    Node *q = malloc(sizeof(Node));
    if (q == NULL) return;
    q->val = y;
    q->next = p->next;
    p->next = q;
    if (p == tail) tail = q;
    size++;
}

void delete_value(int x) {
    Node *prev = NULL;
    Node *cur = head;
    while (cur != NULL && cur->val != x) {
        prev = cur;
        cur = cur->next;
    }
    if (cur == NULL) return;
    if (prev == NULL) head = cur->next;
    else prev->next = cur->next;
    if (cur == tail) tail = prev;
    free(cur);
    size--;
}

int query(int k) {
    Node *p = head;
    for (int i = 1; i < k && p != NULL; i++) p = p->next;
    return p != NULL ? p->val : -1;
}

int main(void) {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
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
        size++;
    }
    for (int i = 0; i < q; i++) {
        char op[4];
        if (scanf("%3s", op) != 1) return 0;
        if (op[0] == 'I') {
            int x, y;
            if (scanf("%d %d", &x, &y) != 2) return 0;
            Node *p = find_node(x);
            if (p != NULL) insert_after(p, y);
        } else if (op[0] == 'D') {
            int x;
            if (scanf("%d", &x) != 1) return 0;
            delete_value(x);
        } else {
            int k;
            if (scanf("%d", &k) != 1) return 0;
            printf("%d\n", query(k));
        }
    }
    int first = 1;
    for (Node *p = head; p != NULL; p = p->next) {
        if (!first) putchar(' ');
        printf("%d", p->val);
        first = 0;
    }
    putchar('\n');
    while (head != NULL) {
        Node *next = head->next;
        free(head);
        head = next;
    }
    return 0;
}

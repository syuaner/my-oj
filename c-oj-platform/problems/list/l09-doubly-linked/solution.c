#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *prev;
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

Node *new_node(int v) {
    Node *node = malloc(sizeof(Node));
    if (node == NULL) return NULL;
    node->val = v;
    node->prev = node->next = NULL;
    return node;
}

void insert_before(Node *pos, int v) {
    Node *node = new_node(v);
    if (node == NULL) return;
    node->next = pos;
    node->prev = pos->prev;
    if (pos->prev != NULL) pos->prev->next = node;
    else head = node;
    pos->prev = node;
    size++;
}

void insert_after(Node *pos, int v) {
    Node *node = new_node(v);
    if (node == NULL) return;
    node->prev = pos;
    node->next = pos->next;
    if (pos->next != NULL) pos->next->prev = node;
    else tail = node;
    pos->next = node;
    size++;
}

void delete_node(int x) {
    Node *p = find_node(x);
    if (p == NULL) return;
    if (p->prev != NULL) p->prev->next = p->next;
    else head = p->next;
    if (p->next != NULL) p->next->prev = p->prev;
    else tail = p->prev;
    free(p);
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
        Node *node = new_node(x);
        if (node == NULL) return 0;
        if (head == NULL) head = tail = node;
        else {
            tail->next = node;
            node->prev = tail;
            tail = node;
        }
        size++;
    }
    for (int i = 0; i < q; i++) {
        char op[4];
        if (scanf("%3s", op) != 1) return 0;
        if (op[0] == 'L' || op[0] == 'R') {
            int x, y;
            if (scanf("%d %d", &x, &y) != 2) return 0;
            Node *p = find_node(x);
            if (p == NULL) continue;
            if (op[0] == 'L') insert_before(p, y);
            else insert_after(p, y);
        } else if (op[0] == 'D') {
            int x;
            if (scanf("%d", &x) != 1) return 0;
            delete_node(x);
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
    first = 1;
    for (Node *p = tail; p != NULL; p = p->prev) {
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

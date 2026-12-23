void insertAt(Node*& head, int pos, int v) {
    if (pos <= 0 || head == nullptr) {
        head = new Node{v, head};
        return;
    }
    Node* cur = head;
    for (int i = 0; i < pos - 1 && cur->next != nullptr; ++i) {
        cur = cur->next;
    }
    cur->next = new Node{v, cur->next};
}

void eraseAt(Node*& head, int pos) {
    if (pos < 0 || head == nullptr) return;
    if (pos == 0) {
        Node* tmp = head;
        head = head->next;
        delete tmp;
        return;
    }
    Node* cur = head;
    for (int i = 0; i < pos - 1 && cur->next != nullptr; ++i) {
        cur = cur->next;
    }
    if (cur->next == nullptr) return;
    Node* target = cur->next;
    cur->next = target->next;
    delete target;
}

int find(Node* head, int v) {
    int idx = 0;
    for (Node* cur = head; cur != nullptr; cur = cur->next, ++idx) {
        if (cur->val == v) return idx;
    }
    return -1;
}

void clear(Node*& head) {
    while (head != nullptr) {
        Node* nxt = head->next;
        delete head;
        head = nxt;
    }
}

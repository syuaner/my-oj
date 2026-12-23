void pushFront(Node*& head, int v) {
    head = new Node{v, head};
}

void popFront(Node*& head) {
    if (head == nullptr) return;
    Node* old = head;
    head = head->next;
    delete old;
}

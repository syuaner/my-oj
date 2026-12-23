int josephus(int n, int k) {
    struct Node {
        int id;
        Node* next;
    };

    Node* head = new Node{1, nullptr};
    Node* tail = head;
    for (int i = 2; i <= n; ++i) {
        tail->next = new Node{i, nullptr};
        tail = tail->next;
    }
    tail->next = head;

    Node* prev = tail;
    int rem = n;
    while (rem > 1) {
        int steps = (k - 1) % rem;
        for (int s = 0; s < steps; ++s) {
            prev = prev->next;
        }
        Node* target = prev->next;
        prev->next = target->next;
        delete target;
        --rem;
    }

    int ans = prev->id;
    delete prev;
    return ans;
}

class Stack {
public:
    Stack() = default;
    Stack(const Stack&) = delete;
    Stack& operator=(const Stack&) = delete;

    ~Stack() {
        while (head_ != nullptr) {
            Node* nxt = head_->next;
            delete head_;
            head_ = nxt;
        }
    }

    void push(int x) {
        head_ = new Node{x, head_};
        ++size_;
    }

    void pop() {
        if (head_ == nullptr) return;
        Node* tmp = head_;
        head_ = head_->next;
        delete tmp;
        --size_;
    }

    int top() const {
        return head_->val;
    }

    int size() const {
        return size_;
    }

    bool empty() const {
        return size_ == 0;
    }

private:
    struct Node {
        int val;
        Node* next;
    };

    Node* head_ = nullptr;
    int size_ = 0;
};

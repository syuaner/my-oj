class IntArray {
public:
    explicit IntArray(int n = 0)
        : data_(n > 0 ? new int[n]{} : nullptr), n_(n) {}

    IntArray(const IntArray& other)
        : data_(other.n_ > 0 ? new int[other.n_] : nullptr), n_(other.n_) {
        for (int i = 0; i < n_; ++i) {
            data_[i] = other.data_[i];
        }
    }

    IntArray& operator=(const IntArray& other) {
        if (this == &other) return *this;
        int* nd = other.n_ > 0 ? new int[other.n_] : nullptr;
        for (int i = 0; i < other.n_; ++i) {
            nd[i] = other.data_[i];
        }
        delete[] data_;
        data_ = nd;
        n_ = other.n_;
        return *this;
    }

    ~IntArray() {
        delete[] data_;
    }

    int size() const { return n_; }
    int& at(int i) { return data_[i]; }
    const int& at(int i) const { return data_[i]; }

private:
    int* data_;
    int n_;
};

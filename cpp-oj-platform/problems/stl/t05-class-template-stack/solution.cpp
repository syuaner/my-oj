#include <cstddef>
#include <stdexcept>
#include <vector>

template <class T>
class Stack {
    std::vector<T> data_;
public:
    void push(const T& x) {
        data_.push_back(x);
    }

    void pop() {
        if (data_.empty()) {
            throw std::out_of_range("empty stack");
        }
        data_.pop_back();
    }

    const T& top() const {
        if (data_.empty()) {
            throw std::out_of_range("empty stack");
        }
        return data_.back();
    }

    std::size_t size() const {
        return data_.size();
    }

    bool empty() const {
        return data_.empty();
    }
};

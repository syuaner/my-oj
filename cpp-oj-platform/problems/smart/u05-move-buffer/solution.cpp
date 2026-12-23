#include <algorithm>
#include <cstddef>

class Buffer {
public:
    explicit Buffer(std::size_t n = 0)
        : data_(n > 0 ? new int[n]{} : nullptr), size_(n) {}

    Buffer(const Buffer& other)
        : data_(other.size_ > 0 ? new int[other.size_] : nullptr), size_(other.size_) {
        if (size_ > 0) {
            std::copy(other.data_, other.data_ + size_, data_);
        }
    }

    Buffer& operator=(const Buffer& other) {
        if (this == &other) return *this;
        int* new_data = other.size_ > 0 ? new int[other.size_] : nullptr;
        if (other.size_ > 0) {
            std::copy(other.data_, other.data_ + other.size_, new_data);
        }
        delete[] data_;
        data_ = new_data;
        size_ = other.size_;
        return *this;
    }

    Buffer(Buffer&& other) noexcept : data_(other.data_), size_(other.size_) {
        other.data_ = nullptr;
        other.size_ = 0;
    }

    Buffer& operator=(Buffer&& other) noexcept {
        if (this == &other) return *this;
        delete[] data_;
        data_ = other.data_;
        size_ = other.size_;
        other.data_ = nullptr;
        other.size_ = 0;
        return *this;
    }

    ~Buffer() {
        delete[] data_;
    }

    std::size_t size() const { return size_; }
    int* data() { return data_; }
    const int* data() const { return data_; }
    int& operator[](std::size_t i) { return data_[i]; }
    const int& operator[](std::size_t i) const { return data_[i]; }

private:
    int* data_;
    std::size_t size_;
};

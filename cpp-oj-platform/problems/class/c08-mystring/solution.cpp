#include <cstddef>
#include <cstring>
#include <iostream>

class MyString {
public:
    MyString() : data_(new char[1]{'\0'}), len_(0) {}

    MyString(const char* s) : data_(nullptr), len_(0) {
        if (s == nullptr) {
            data_ = new char[1]{'\0'};
            len_ = 0;
        } else {
            len_ = std::strlen(s);
            data_ = new char[len_ + 1];
            std::memcpy(data_, s, len_ + 1);
        }
    }

    MyString(const MyString& other)
        : data_(new char[other.len_ + 1]), len_(other.len_) {
        std::memcpy(data_, other.data_, len_ + 1);
    }

    MyString& operator=(const MyString& other) {
        if (this == &other) return *this;
        char* nd = new char[other.len_ + 1];
        std::memcpy(nd, other.data_, other.len_ + 1);
        delete[] data_;
        data_ = nd;
        len_ = other.len_;
        return *this;
    }

    ~MyString() {
        delete[] data_;
    }

    std::size_t size() const { return len_; }
    const char* c_str() const { return data_; }
    char& operator[](std::size_t i) { return data_[i]; }
    const char& operator[](std::size_t i) const { return data_[i]; }

    MyString operator+(const MyString& rhs) const {
        MyString res;
        delete[] res.data_;
        res.len_ = len_ + rhs.len_;
        res.data_ = new char[res.len_ + 1];
        std::memcpy(res.data_, data_, len_);
        std::memcpy(res.data_ + len_, rhs.data_, rhs.len_ + 1);
        return res;
    }

    bool operator==(const MyString& rhs) const {
        return len_ == rhs.len_ && std::strcmp(data_, rhs.data_) == 0;
    }

    friend std::ostream& operator<<(std::ostream& os, const MyString& s) {
        return os << s.data_;
    }

private:
    char* data_;
    std::size_t len_;
};

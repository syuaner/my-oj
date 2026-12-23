#include <string>

class StringBuilder {
public:
    StringBuilder& append(const std::string& s) {
        buf_ += s;
        return *this;
    }

    StringBuilder& append(int x) {
        buf_ += std::to_string(x);
        return *this;
    }

    std::string str() const {
        return buf_;
    }

    void clear() {
        buf_.clear();
    }

private:
    std::string buf_;
};

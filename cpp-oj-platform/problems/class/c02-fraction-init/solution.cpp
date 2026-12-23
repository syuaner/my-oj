#include <cstdlib>
#include <numeric>
#include <string>

class Fraction {
public:
    Fraction(long long num = 0, long long den = 1) : num_(num), den_(den) {
        if (den_ < 0) {
            num_ = -num_;
            den_ = -den_;
        }
        if (num_ == 0) {
            den_ = 1;
        } else {
            long long g = std::gcd(std::llabs(num_), den_);
            num_ /= g;
            den_ /= g;
        }
    }

    std::string str() const {
        return std::to_string(num_) + "/" + std::to_string(den_);
    }

private:
    long long num_;
    long long den_;
};

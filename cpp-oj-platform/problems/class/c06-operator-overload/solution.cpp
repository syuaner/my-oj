#include <cstdlib>
#include <iostream>
#include <numeric>

class Fraction {
public:
    Fraction(long long num = 0, long long den = 1) : num_(num), den_(den) {
        normalize();
    }

    Fraction operator+(const Fraction& rhs) const {
        return Fraction(num_ * rhs.den_ + rhs.num_ * den_, den_ * rhs.den_);
    }

    Fraction operator-(const Fraction& rhs) const {
        return Fraction(num_ * rhs.den_ - rhs.num_ * den_, den_ * rhs.den_);
    }

    Fraction operator*(const Fraction& rhs) const {
        return Fraction(num_ * rhs.num_, den_ * rhs.den_);
    }

    Fraction operator/(const Fraction& rhs) const {
        return Fraction(num_ * rhs.den_, den_ * rhs.num_);
    }

    bool operator==(const Fraction& rhs) const {
        return num_ == rhs.num_ && den_ == rhs.den_;
    }

    bool operator<(const Fraction& rhs) const {
        return num_ * rhs.den_ < rhs.num_ * den_;
    }

    friend std::ostream& operator<<(std::ostream& os, const Fraction& f) {
        return os << f.num_ << '/' << f.den_;
    }

    friend std::istream& operator>>(std::istream& is, Fraction& f) {
        long long a = 0, b = 1;
        char slash = 0;
        if (is >> a >> slash >> b) {
            f = Fraction(a, b);
        }
        return is;
    }

private:
    long long num_;
    long long den_;

    void normalize() {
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
};

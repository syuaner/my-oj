#include <string>

long long power(long long base, int exp = 2) {
    long long res = 1;
    while (exp > 0) {
        if (exp & 1) res *= base;
        exp >>= 1;
        if (exp > 0) base *= base;
    }
    return res;
}

std::string repeat(const std::string& s, int times = 2, const std::string& sep = "") {
    if (times <= 0) return "";
    std::string res;
    res.reserve(s.size() * static_cast<std::size_t>(times) +
                sep.size() * static_cast<std::size_t>(times - 1));
    for (int i = 0; i < times; ++i) {
        if (i > 0) res += sep;
        res += s;
    }
    return res;
}

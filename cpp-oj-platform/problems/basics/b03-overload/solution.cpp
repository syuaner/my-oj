#include <string>

int maxOf(int a, int b) {
    return a >= b ? a : b;
}

double maxOf(double a, double b) {
    return a >= b ? a : b;
}

std::string maxOf(const std::string& a, const std::string& b) {
    return a >= b ? a : b;
}

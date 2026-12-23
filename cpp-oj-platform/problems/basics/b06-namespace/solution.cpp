namespace circle {
double area(double r) {
    constexpr double PI = 3.14159265358979323846;
    return PI * r * r;
}
}  // namespace circle

namespace square {
double area(double a) {
    return a * a;
}
}  // namespace square

namespace geo {
namespace util {
double clamp(double x, double lo, double hi) {
    if (x < lo) return lo;
    if (x > hi) return hi;
    return x;
}
}  // namespace util
}  // namespace geo

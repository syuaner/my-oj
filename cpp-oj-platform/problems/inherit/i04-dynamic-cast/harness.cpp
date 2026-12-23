#include <iomanip>
#include <iostream>
#include <type_traits>
#include <vector>

struct Shape {
    virtual ~Shape() = default;
    virtual double area() const = 0;
};

class Circle : public Shape {
public:
    double r;
    explicit Circle(double r) : r(r) {}
    double area() const override { return 3.14159265358979323846 * r * r; }
};

class Rect : public Shape {
public:
    double w, h;
    Rect(double w, double h) : w(w), h(h) {}
    double area() const override { return w * h; }
};

#include "user.hpp"

static_assert(std::is_same_v<decltype(&countCircles), int (*)(Shape**, int)>,
              "签名不对：需要 int countCircles(Shape** arr, int n)");
static_assert(std::is_same_v<decltype(&growCircles), void (*)(Shape**, int, double)>,
              "签名不对：需要 void growCircles(Shape** arr, int n, double d)");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    double d;
    if (!(std::cin >> n >> d)) return 0;

    std::vector<Shape*> shapes(static_cast<std::size_t>(n), nullptr);
    for (int i = 0; i < n; ++i) {
        char kind;
        std::cin >> kind;
        if (kind == 'C') {
            double r;
            std::cin >> r;
            shapes[i] = new Circle(r);
        } else if (kind == 'R') {
            double w, h;
            std::cin >> w >> h;
            shapes[i] = new Rect(w, h);
        } else if (kind == 'N') {
            shapes[i] = nullptr;
        }
    }

    Shape** arr = shapes.empty() ? nullptr : shapes.data();
    std::cout << countCircles(arr, n) << '\n';
    growCircles(arr, n, d);

    std::cout << std::fixed << std::setprecision(6);
    double total = 0.0;
    for (const Shape* s : shapes) {
        if (s != nullptr) {
            double a = s->area();
            total += a;
            std::cout << a << '\n';
        }
    }
    std::cout << total << '\n';

    for (Shape* s : shapes) {
        delete s;
    }
    return 0;
}

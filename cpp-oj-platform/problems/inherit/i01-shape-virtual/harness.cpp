#include <cmath>
#include <iomanip>
#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "user.hpp"

static_assert(std::has_virtual_destructor_v<Shape>,
              "Shape 必须声明虚析构函数");
static_assert(std::is_abstract_v<Shape>,
              "Shape 必须是包含纯虚函数的抽象基类");
static_assert(std::is_base_of_v<Shape, Circle>, "Circle 必须继承自 Shape");
static_assert(std::is_base_of_v<Shape, Rect>, "Rect 必须继承自 Shape");
static_assert(std::is_base_of_v<Shape, Triangle>, "Triangle 必须继承自 Shape");

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    if (!(std::cin >> n)) return 0;

    std::vector<Shape*> shapes;
    shapes.reserve(static_cast<std::size_t>(n));

    for (int i = 0; i < n; ++i) {
        char kind;
        std::cin >> kind;
        if (kind == 'C') {
            double r;
            std::cin >> r;
            shapes.push_back(new Circle(r));
        } else if (kind == 'R') {
            double w, h;
            std::cin >> w >> h;
            shapes.push_back(new Rect(w, h));
        } else if (kind == 'T') {
            double a, b, c;
            std::cin >> a >> b >> c;
            shapes.push_back(new Triangle(a, b, c));
        }
    }

    std::cout << std::fixed << std::setprecision(6);
    double total = 0.0;
    for (const Shape* s : shapes) {
        double a = s->area();
        total += a;
        std::cout << s->name() << ' ' << a << '\n';
    }
    std::cout << total << '\n';

    for (Shape* s : shapes) {
        delete s;
    }
    return 0;
}

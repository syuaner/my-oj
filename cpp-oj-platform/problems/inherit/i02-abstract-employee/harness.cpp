#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <string>
#include <type_traits>
#include <vector>

#include "memcheck.hpp"
#include "user.hpp"

static_assert(std::has_virtual_destructor_v<Employee>,
              "Employee 必须声明虚析构函数");
static_assert(std::is_abstract_v<Employee>,
              "Employee 必须是抽象基类");
static_assert(std::is_base_of_v<Employee, Manager>, "Manager 必须继承自 Employee");
static_assert(std::is_base_of_v<Employee, Engineer>, "Engineer 必须继承自 Employee");
static_assert(std::is_base_of_v<Employee, Intern>, "Intern 必须继承自 Employee");

struct Record {
    char kind;
    std::string name;
    double a;
    double b;
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    if (!(std::cin >> n)) return 0;

    std::vector<Record> recs(static_cast<std::size_t>(n));
    for (int i = 0; i < n; ++i) {
        std::cin >> recs[i].kind >> recs[i].name;
        if (recs[i].kind == 'I') {
            std::cin >> recs[i].a;
            recs[i].b = 0.0;
        } else {
            std::cin >> recs[i].a >> recs[i].b;
        }
    }

    std::vector<Employee*> staff;
    staff.reserve(static_cast<std::size_t>(n));

    memcheck::Scope scope;
    for (const auto& r : recs) {
        if (r.kind == 'M') {
            staff.push_back(new Manager(r.name, r.a, r.b));
        } else if (r.kind == 'E') {
            staff.push_back(new Engineer(r.name, r.a, r.b));
        } else if (r.kind == 'I') {
            staff.push_back(new Intern(r.name, r.a));
        }
    }

    std::sort(staff.begin(), staff.end(), [](const Employee* lhs, const Employee* rhs) {
        double sl = lhs->salary();
        double sr = rhs->salary();
        if (std::fabs(sl - sr) > 1e-9) return sl > sr;
        return lhs->name < rhs->name;
    });

    std::cout << std::fixed << std::setprecision(2);
    for (const Employee* e : staff) {
        std::cout << e->name << ' ' << e->salary() << '\n';
    }

    for (Employee* e : staff) {
        delete e;
    }

    long long leaked = scope.leaked();
    if (leaked != 0) {
        std::cout << "内存泄漏：还有 " << leaked << " 块内存没有 delete\n";
    }
    return 0;
}

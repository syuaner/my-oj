#include <string>
#include <utility>

class Employee {
public:
    std::string name;
    explicit Employee(std::string n) : name(std::move(n)) {}
    virtual ~Employee() = default;
    virtual double salary() const = 0;
};

class Manager : public Employee {
    double base_, bonus_;
public:
    Manager(const std::string& n, double base, double bonus)
        : Employee(n), base_(base), bonus_(bonus) {}
    double salary() const override { return base_ + bonus_; }
};

class Engineer : public Employee {
    double hourly_, hours_;
public:
    Engineer(const std::string& n, double hourly, double hours)
        : Employee(n), hourly_(hourly), hours_(hours) {}
    double salary() const override { return hourly_ * hours_; }
};

class Intern : public Employee {
    double stipend_;
public:
    Intern(const std::string& n, double stipend)
        : Employee(n), stipend_(stipend) {}
    double salary() const override { return stipend_; }
};

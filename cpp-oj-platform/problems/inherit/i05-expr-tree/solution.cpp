#include <istream>
#include <string>

class Expr {
public:
    virtual ~Expr() = default;
    virtual long long eval() const = 0;
};

class Num : public Expr {
    long long val_;
public:
    explicit Num(long long v) : val_(v) {}
    long long eval() const override { return val_; }
};

class Add : public Expr {
    Expr* left_;
    Expr* right_;
public:
    Add(Expr* l, Expr* r) : left_(l), right_(r) {}
    ~Add() override {
        delete left_;
        delete right_;
    }
    long long eval() const override { return left_->eval() + right_->eval(); }
};

class Mul : public Expr {
    Expr* left_;
    Expr* right_;
public:
    Mul(Expr* l, Expr* r) : left_(l), right_(r) {}
    ~Mul() override {
        delete left_;
        delete right_;
    }
    long long eval() const override { return left_->eval() * right_->eval(); }
};

class Neg : public Expr {
    Expr* child_;
public:
    explicit Neg(Expr* c) : child_(c) {}
    ~Neg() override { delete child_; }
    long long eval() const override { return -child_->eval(); }
};

Expr* parse(std::istream& in) {
    std::string tok;
    if (!(in >> tok)) return nullptr;
    if (tok == "+") {
        Expr* l = parse(in);
        Expr* r = parse(in);
        return new Add(l, r);
    }
    if (tok == "*") {
        Expr* l = parse(in);
        Expr* r = parse(in);
        return new Mul(l, r);
    }
    if (tok == "~") {
        Expr* c = parse(in);
        return new Neg(c);
    }
    return new Num(std::stoll(tok));
}

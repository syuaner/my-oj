class Rectangle {
public:
    Rectangle(double w, double h) : w(w), h(h) {}

    double area() const {
        return w * h;
    }

    double perimeter() const {
        return 2.0 * (w + h);
    }

    void scale(double factor) {
        w *= factor;
        h *= factor;
    }

private:
    double w;
    double h;
};

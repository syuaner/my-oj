int countCircles(Shape** arr, int n) {
    int cnt = 0;
    for (int i = 0; i < n; ++i) {
        if (dynamic_cast<Circle*>(arr[i]) != nullptr) {
            ++cnt;
        }
    }
    return cnt;
}

void growCircles(Shape** arr, int n, double d) {
    for (int i = 0; i < n; ++i) {
        if (Circle* c = dynamic_cast<Circle*>(arr[i])) {
            c->r += d;
        }
    }
}

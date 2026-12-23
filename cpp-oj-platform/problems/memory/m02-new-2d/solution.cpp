int** make2D(int r, int c) {
    int** p = new int*[r];
    for (int i = 0; i < r; ++i) {
        p[i] = new int[c]{};
    }
    return p;
}

void free2D(int** p, int r) {
    if (p == nullptr) return;
    for (int i = 0; i < r; ++i) {
        delete[] p[i];
    }
    delete[] p;
}

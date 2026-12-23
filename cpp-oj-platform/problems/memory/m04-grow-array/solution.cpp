void push(IntVec& v, int x) {
    if (v.size == v.cap) {
        int newCap = (v.cap == 0) ? 1 : v.cap * 2;
        int* nd = new int[newCap];
        for (int i = 0; i < v.size; ++i) {
            nd[i] = v.data[i];
        }
        delete[] v.data;
        v.data = nd;
        v.cap = newCap;
    }
    v.data[v.size++] = x;
}

void popBack(IntVec& v) {
    if (v.size > 0) {
        --v.size;
    }
}

int get(const IntVec& v, int idx) {
    return v.data[idx];
}

void destroy(IntVec& v) {
    delete[] v.data;
    v.data = nullptr;
    v.size = 0;
    v.cap = 0;
}

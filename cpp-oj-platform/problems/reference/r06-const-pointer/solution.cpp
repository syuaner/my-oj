int sum(const int* begin, const int* end) {
    int total = 0;
    for (const int* p = begin; p != end; ++p) {
        total += *p;
    }
    return total;
}

void fill(int* const p, int n, int v) {
    for (int i = 0; i < n; ++i) {
        p[i] = v;
    }
}

const char* findChar(const char* s, char c) {
    for (const char* p = s; *p != '\0'; ++p) {
        if (*p == c) return p;
    }
    return nullptr;
}

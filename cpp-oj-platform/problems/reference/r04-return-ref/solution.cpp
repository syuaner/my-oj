int& at(int* arr, int n, int idx) {
    if (idx < 0 || idx >= n) return arr[0];
    return arr[idx];
}

int& maxRef(int* arr, int n) {
    int best = 0;
    for (int i = 1; i < n; ++i) {
        if (arr[i] > arr[best]) {
            best = i;
        }
    }
    return arr[best];
}

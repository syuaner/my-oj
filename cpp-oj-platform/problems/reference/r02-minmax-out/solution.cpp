void minMax(const int* arr, int n, int& mn, int& mx) {
    mn = arr[0];
    mx = arr[0];
    for (int i = 1; i < n; ++i) {
        if (arr[i] < mn) mn = arr[i];
        if (arr[i] > mx) mx = arr[i];
    }
}

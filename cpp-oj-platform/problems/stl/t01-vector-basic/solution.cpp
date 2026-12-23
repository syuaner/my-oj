#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n, q;
    if (!(std::cin >> n >> q)) return 0;

    std::vector<int> a(static_cast<std::size_t>(n));
    for (int i = 0; i < n; ++i) {
        std::cin >> a[i];
    }

    std::sort(a.begin(), a.end());
    a.erase(std::unique(a.begin(), a.end()), a.end());

    std::cout << a.size() << '\n';
    for (std::size_t i = 0; i < a.size(); ++i) {
        std::cout << a[i] << (i + 1 == a.size() ? '\n' : ' ');
    }

    for (int i = 0; i < q; ++i) {
        int x;
        std::cin >> x;
        std::cout << (std::binary_search(a.begin(), a.end(), x) ? "YES\n" : "NO\n");
    }
    return 0;
}

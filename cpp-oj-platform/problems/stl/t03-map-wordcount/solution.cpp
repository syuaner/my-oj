#include <algorithm>
#include <iostream>
#include <map>
#include <string>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int k;
    if (!(std::cin >> k)) return 0;

    std::map<std::string, int> freq;
    std::string word;
    while (std::cin >> word) {
        ++freq[word];
    }

    std::vector<std::pair<std::string, int>> items(freq.begin(), freq.end());
    std::sort(items.begin(), items.end(), [](const auto& a, const auto& b) {
        if (a.second != b.second) return a.second > b.second;
        return a.first < b.first;
    });

    int limit = std::min(k, static_cast<int>(items.size()));
    for (int i = 0; i < limit; ++i) {
        std::cout << items[i].first << ' ' << items[i].second << '\n';
    }
    return 0;
}

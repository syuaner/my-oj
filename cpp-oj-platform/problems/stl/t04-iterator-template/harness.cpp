#include <iostream>
#include <string>
#include <utility>
#include <vector>

#include "user.hpp"

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    // 1. 原生指针 int*
    int n1, t1;
    if (!(std::cin >> n1 >> t1)) return 0;
    int* raw = n1 > 0 ? new int[static_cast<std::size_t>(n1)] : nullptr;
    for (int i = 0; i < n1; ++i) std::cin >> raw[i];

    int* p_found = myFind(raw, raw + n1, t1);
    std::cout << (p_found == raw + n1 ? -1 : static_cast<int>(p_found - raw)) << '\n';
    myReverse(raw, raw + n1);
    if (n1 == 0) {
        std::cout << "EMPTY\n";
    } else {
        for (int i = 0; i < n1; ++i) {
            std::cout << raw[i] << (i + 1 == n1 ? '\n' : ' ');
        }
    }
    delete[] raw;

    // 2. std::vector<int>::iterator
    int n2, t2;
    std::cin >> n2 >> t2;
    std::vector<int> vec(static_cast<std::size_t>(n2));
    for (int i = 0; i < n2; ++i) std::cin >> vec[i];

    auto v_found = myFind(vec.begin(), vec.end(), t2);
    std::cout << (v_found == vec.end() ? -1 : static_cast<int>(v_found - vec.begin())) << '\n';
    myReverse(vec.begin(), vec.end());
    if (vec.empty()) {
        std::cout << "EMPTY\n";
    } else {
        for (std::size_t i = 0; i < vec.size(); ++i) {
            std::cout << vec[i] << (i + 1 == vec.size() ? '\n' : ' ');
        }
    }

    // 3. std::string::iterator
    std::string s;
    char ch;
    std::cin >> s >> ch;
    if (s == "-") s.clear();

    auto s_found = myFind(s.begin(), s.end(), ch);
    std::cout << (s_found == s.end() ? -1 : static_cast<int>(s_found - s.begin())) << '\n';
    myReverse(s.begin(), s.end());
    std::cout << (s.empty() ? "EMPTY" : s) << '\n';

    return 0;
}

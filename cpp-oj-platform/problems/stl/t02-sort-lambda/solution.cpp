#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Student {
    std::string name;
    int chinese;
    int math;
    int english;
    int total() const { return chinese + math + english; }
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n, k;
    if (!(std::cin >> n >> k)) return 0;

    std::vector<Student> stu(static_cast<std::size_t>(n));
    for (int i = 0; i < n; ++i) {
        std::cin >> stu[i].name >> stu[i].chinese >> stu[i].math >> stu[i].english;
    }

    std::sort(stu.begin(), stu.end(), [](const Student& a, const Student& b) {
        if (a.total() != b.total()) return a.total() > b.total();
        if (a.math != b.math) return a.math > b.math;
        return a.name < b.name;
    });

    for (int i = 0; i < k; ++i) {
        std::cout << stu[i].name << ' ' << stu[i].total() << '\n';
    }
    return 0;
}

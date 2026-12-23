#include <iostream>
#include <memory>
#include <string>
#include <utility>
#include <vector>

struct Task {
    int id;
    std::string name;
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int q;
    if (!(std::cin >> q)) return 0;

    std::vector<std::unique_ptr<Task>> queues[2];
    std::string op;
    for (int i = 0; i < q; ++i) {
        std::cin >> op;
        if (op == "ADD") {
            int idx, id;
            std::string name;
            std::cin >> idx >> id >> name;
            queues[idx].push_back(std::make_unique<Task>(Task{id, name}));
        } else if (op == "MOVE") {
            int from, to;
            std::cin >> from >> to;
            if (!queues[from].empty() && from != to) {
                queues[to].push_back(std::move(queues[from].back()));
                queues[from].pop_back();
            }
        } else if (op == "DROP") {
            int idx;
            std::cin >> idx;
            if (!queues[idx].empty()) {
                queues[idx].pop_back();
            }
        } else if (op == "SHOW") {
            int idx;
            std::cin >> idx;
            if (queues[idx].empty()) {
                std::cout << "EMPTY\n";
            } else {
                for (std::size_t j = 0; j < queues[idx].size(); ++j) {
                    if (j > 0) std::cout << ' ';
                    std::cout << queues[idx][j]->id << ':' << queues[idx][j]->name;
                }
                std::cout << '\n';
            }
        }
    }
    return 0;
}

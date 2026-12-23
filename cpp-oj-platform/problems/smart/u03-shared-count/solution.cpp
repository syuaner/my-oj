#include <iostream>
#include <memory>
#include <string>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int m, q;
    if (!(std::cin >> m >> q)) return 0;

    std::vector<std::shared_ptr<int>> slots(static_cast<std::size_t>(m));
    std::string op;
    for (int i = 0; i < q; ++i) {
        std::cin >> op;
        if (op == "CREATE") {
            int idx, v;
            std::cin >> idx >> v;
            slots[idx] = std::make_shared<int>(v);
        } else if (op == "COPY") {
            int dst, src;
            std::cin >> dst >> src;
            slots[dst] = slots[src];
        } else if (op == "RESET") {
            int idx;
            std::cin >> idx;
            slots[idx].reset();
        } else if (op == "COUNT") {
            int idx;
            std::cin >> idx;
            std::cout << slots[idx].use_count() << '\n';
        } else if (op == "VAL") {
            int idx;
            std::cin >> idx;
            if (slots[idx]) {
                std::cout << *slots[idx] << '\n';
            } else {
                std::cout << "NULL\n";
            }
        }
    }
    return 0;
}

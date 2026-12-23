#include <iostream>
#include <vector>
using namespace std;

bool isPrime(int x) {
    if (x < 2) return false;
    if (x == 2) return true;
    if (x % 2 == 0) return false;
    for (int d = 3; d <= x / d; d += 2) {
        if (x % d == 0) return false;
    }
    return true;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> a(n);
    for (auto& x : a) {
        cin >> x;
    }

    int count = 0;
    int max_prime = -1;
    for (auto x : a) {
        if (isPrime(x)) {
            ++count;
            if (x > max_prime) max_prime = x;
        }
    }

    if (count == 0) {
        cout << "0 none\n";
    } else {
        cout << count << ' ' << max_prime << '\n';
    }
    return 0;
}

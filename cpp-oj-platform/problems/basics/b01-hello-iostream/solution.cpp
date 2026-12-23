#include <iomanip>
#include <iostream>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    long long sum = 0;
    for (int i = 0; i < n; ++i) {
        long long x;
        cin >> x;
        sum += x;
    }
    double avg = static_cast<double>(sum) / n;
    cout << sum << ' ' << fixed << setprecision(2) << avg << '\n';
    return 0;
}

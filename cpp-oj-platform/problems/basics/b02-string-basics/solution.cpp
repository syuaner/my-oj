#include <algorithm>
#include <cctype>
#include <iostream>
#include <string>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s, sub;
    if (!getline(cin, s)) return 0;
    if (!getline(cin, sub)) return 0;

    string rev = s;
    reverse(rev.begin(), rev.end());

    string upper = s;
    for (char& ch : upper) {
        ch = static_cast<char>(toupper(static_cast<unsigned char>(ch)));
    }

    size_t cnt = 0;
    size_t pos = 0;
    while ((pos = s.find(sub, pos)) != string::npos) {
        ++cnt;
        pos += sub.size();
    }

    cout << s.size() << '\n';
    cout << rev << '\n';
    cout << upper << '\n';
    cout << cnt << '\n';
    return 0;
}

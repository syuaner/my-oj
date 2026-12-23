#include <cctype>
#include <string>

int countVowels(const std::string& s) {
    int cnt = 0;
    for (char ch : s) {
        char lo = static_cast<char>(std::tolower(static_cast<unsigned char>(ch)));
        if (lo == 'a' || lo == 'e' || lo == 'i' || lo == 'o' || lo == 'u') {
            ++cnt;
        }
    }
    return cnt;
}

void toUpperInPlace(std::string& s) {
    for (char& ch : s) {
        ch = static_cast<char>(std::toupper(static_cast<unsigned char>(ch)));
    }
}

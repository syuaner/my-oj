#include <cstring>

char* concatNew(const char* a, const char* b) {
    std::size_t la = std::strlen(a);
    std::size_t lb = std::strlen(b);
    char* res = new char[la + lb + 1];
    std::memcpy(res, a, la);
    std::memcpy(res + la, b, lb + 1);
    return res;
}

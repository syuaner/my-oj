#include <utility>

template <class It, class T>
It myFind(It first, It last, const T& val) {
    for (; first != last; ++first) {
        if (*first == val) return first;
    }
    return last;
}

template <class It>
void myReverse(It first, It last) {
    while (first != last) {
        --last;
        if (first == last) break;
        std::swap(*first, *last);
        ++first;
    }
}

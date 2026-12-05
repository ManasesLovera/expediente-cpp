#include <iostream>

int sum() {
    return 0;
}

template <typename T, typename... Rest>
int sum(T first, Rest... rest) {
    return first + sum(rest...);
}

int main() {
    std::cout << sum(1, 2, 3, 4) << "\n";
}

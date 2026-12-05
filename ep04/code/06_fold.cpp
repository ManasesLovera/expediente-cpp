#include <iostream>

template <typename... Ts>
auto sum(Ts... values) {
    return (values + ...);
}

int main() {
    std::cout << sum(1, 2, 3, 4) << "\n";
}

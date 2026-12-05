#include <iostream>
#include <memory>

auto doble(int x) { return x * 2; }        // deduce int

constexpr int suma_hasta(int n) {          // bucle en constexpr
    int s = 0;
    for (int i = 1; i <= n; ++i) s += i;
    return s;
}

template <typename T>
constexpr T pi = T(3.1415926535897932385L);  // variable template

int main() {
    auto mayor = [](auto a, auto b) { return a > b ? a : b; };
    auto p = std::make_unique<int>(0b1010);   // 10 en binario
    int millon = 1'000'000;
    std::cout << doble(*p) << ' ' << mayor(2.5, 1.0) << ' '
              << suma_hasta(4) << ' ' << pi<float> << ' '
              << millon << '\n';
}

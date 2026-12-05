#include <iostream>

void imprime() { std::cout << '\n'; }

template <typename T, typename... Resto>
void imprime(T primero, Resto... resto) {
    std::cout << primero << ' ';
    imprime(resto...);
}

int main() { imprime(1, "dos", 3.5, 'c'); }

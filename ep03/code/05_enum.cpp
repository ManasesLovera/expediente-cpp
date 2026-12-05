#include <iostream>

enum Color { rojo, azul };
enum class Estado { rojo, verde };  // sin choque de nombres

int main() {
    Estado e = Estado::verde;
    int n = rojo;                    // enum viejo: se convierte solo
    // int m = e;                    // enum class: error
    std::cout << n << ' ' << static_cast<int>(e) << '\n';
}

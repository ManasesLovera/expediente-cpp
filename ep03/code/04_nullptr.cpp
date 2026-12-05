#include <cstddef>
#include <iostream>

void f(int)         { std::cout << "f(int)\n"; }
void f(const char*) { std::cout << "f(puntero)\n"; }

int main() {
    f(0);        // f(int)
    f(nullptr);  // f(puntero)
    f(NULL);     // ¿cuál?
}

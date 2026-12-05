#include <iostream>
#include <memory>

struct Archivo {
    ~Archivo() { std::cout << "cerrado\n"; }
};

int main() {
    std::unique_ptr<Archivo> a(new Archivo);
    std::unique_ptr<Archivo> b = std::move(a);  // pasa el dueño
    std::cout << (a ? "a" : "a vacío") << '\n';
}   // b sale de ámbito: delete automático

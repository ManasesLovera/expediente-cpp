#include <iostream>

void suma_uno(int& r) { r = r + 1; }

int main() {
    int x = 41;
    int* p = &x;          // p guarda la direccion de x
    suma_uno(x);          // r es otro nombre de x
    std::cout << *p << "\n";
    int* v = new int[3];  // memoria dinamica
    v[0] = *p;
    delete[] v;           // new[] se libera con delete[]
}

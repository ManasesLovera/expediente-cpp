#include <iostream>

void procesa() {
    int* datos = new int[1000];
    datos[0] = 42;
    std::cout << datos[0] << "\n";
}   // falta: delete[] datos;

int main() {
    procesa();
}

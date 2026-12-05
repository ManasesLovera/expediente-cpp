#include <cstdio>

class Pila {
    int datos[16];
    int tope = 0;
public:
    void push(int v) { datos[tope++] = v; }
    int  pop()       { return datos[--tope]; }
};

int main() {
    Pila p;
    p.tope = 99;   // intento de tocar los datos desde afuera
    return 0;
}

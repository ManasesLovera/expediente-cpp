#include <cstdio>

class Pila {
    int datos[16];
    int tope = 0;                 // privado: solo la clase lo toca
public:
    void push(int v) { datos[tope++] = v; }
    int  pop()       { return datos[--tope]; }
};

int main() {
    Pila p;
    p.push(42);
    std::printf("%d\n", p.pop());
    return 0;
}

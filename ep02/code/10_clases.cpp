#include <iostream>

class Figura {
public:
    virtual ~Figura() {}
    virtual double area() const { return 0; }
};

class Cuadrado : public Figura {
    double lado;
public:
    Cuadrado(double l) : lado(l) {}
    double area() const { return lado * lado; }
};

int main() {
    Figura* f = new Cuadrado(3);
    std::cout << f->area() << "\n";
    delete f;
}

#include <iostream>

struct Figura {
    double area() const { return 0; }   // sin virtual
};
struct Cuadrado : Figura {
    double area() const { return 9; }
};

int main() {
    Cuadrado c;
    Figura& f = c;
    std::cout << f.area() << "\n";
}

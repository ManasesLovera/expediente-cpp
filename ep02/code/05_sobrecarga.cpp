#include <iostream>

double area(double r)         { return 3.14159 * r * r; }
double area(double b, double h) { return b * h; }

int main() {
    std::cout << area(1.0) << " "
              << area(2.0, 3.0) << "\n";
}

#include <iostream>

int main() {
    int a = 7, b = 2;
    double d = 7 / 2;      // division entera
    std::cout << a / b << " " << d << " "
              << a / 2.0 << "\n";
    for (int i = 0; i < 3; ++i)
        if (i % 2 == 0) std::cout << i;
    std::cout << "\n";
}

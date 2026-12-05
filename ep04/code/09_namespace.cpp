#include <iostream>

namespace shop::cart::tax {
    double rate = 0.16;
}

int main() {
    std::cout << shop::cart::tax::rate << "\n";
}

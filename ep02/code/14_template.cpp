#include <iostream>
#include <string>

template <typename T>
T mayor(T a, T b) { return a < b ? b : a; }

int main() {
    std::cout << mayor(3, 7) << " "
              << mayor(2.5, 1.5) << " "
              << mayor(std::string("ana"), std::string("eva")) << "\n";
}

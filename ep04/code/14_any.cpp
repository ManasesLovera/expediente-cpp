#include <any>
#include <iostream>
#include <string>

int main() {
    std::any box = 7;
    box = std::string("seven");

    std::cout << std::any_cast<std::string>(box) << "\n";
}

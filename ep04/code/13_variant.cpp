#include <iostream>
#include <string>
#include <variant>

int main() {
    std::variant<int, std::string> cell = 42;
    cell = std::string("hello");

    if (std::holds_alternative<std::string>(cell)) {
        std::cout << std::get<std::string>(cell) << "\n";
    }

    try {
        std::cout << std::get<int>(cell) << "\n";
    } catch (const std::bad_variant_access& e) {
        std::cout << "error: " << e.what() << "\n";
    }
}

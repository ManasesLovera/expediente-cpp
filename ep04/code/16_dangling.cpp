#include <iostream>
#include <string>
#include <string_view>

std::string make_greeting() {
    return "Hello from a temporary string";
}

int main() {
    std::string_view view = make_greeting();
    std::cout << view << "\n";
}

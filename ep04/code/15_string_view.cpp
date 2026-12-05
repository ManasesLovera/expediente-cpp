#include <iostream>
#include <string>
#include <string_view>

std::size_t count_spaces(std::string_view text) {
    std::size_t n = 0;
    for (char c : text) {
        if (c == ' ') ++n;
    }
    return n;
}

int main() {
    std::string title = "less ceremony in C++17";
    std::cout << count_spaces(title) << "\n";
    std::cout << count_spaces("no copies here") << "\n";
}

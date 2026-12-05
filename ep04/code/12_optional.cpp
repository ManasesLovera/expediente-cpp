#include <iostream>
#include <optional>
#include <string>

std::optional<int> find_age(const std::string& name) {
    if (name == "Ana") {
        return 31;
    }
    return std::nullopt;
}

int main() {
    if (auto age = find_age("Ana")) {
        std::cout << "Ana: " << *age << "\n";
    }
    std::cout << "Luis: " << find_age("Luis").value_or(0) << "\n";
}

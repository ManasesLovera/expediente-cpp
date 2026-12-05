#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, int> stock{{"apple", 3}, {"pear", 5}};

    if (auto it = stock.find("pear"); it != stock.end()) {
        std::cout << "pear: " << it->second << "\n";
    }

    for (const auto& [name, count] : stock) {
        std::cout << name << " = " << count << "\n";
    }
}

#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, int> stock{{"apple", 3}};

    if (auto it = stock.find("apple"); it != stock.end()) {
        std::cout << "apples: " << it->second << "\n";
    }
    // "it" no longer exists here
}

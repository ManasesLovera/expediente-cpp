#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, int> stock{{"apple", 3}, {"pear", 5}};

    std::map<std::string, int>::iterator it = stock.find("pear");
    if (it != stock.end()) {
        std::cout << "pear: " << it->second << "\n";
    }

    for (const std::pair<const std::string, int>& item : stock) {
        std::cout << item.first << " = " << item.second << "\n";
    }
}

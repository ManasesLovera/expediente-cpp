#include <array>
#include <iostream>
#include <string>
#include <unordered_map>

int main() {
    std::array<int, 3> a{{10, 20, 30}};
    std::unordered_map<std::string, int> stock;
    stock["tornillo"] = 120;
    stock["tuerca"] = 75;
    std::cout << a.size() << ' ' << stock["tuerca"] << '\n';
}

#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, int> edad{{"Ana", 31}, {"Luis", 27}};
    auto it = edad.find("Ana");      // std::map<...>::iterator
    decltype(it->second) copia = 0;  // int
    for (const auto& par : edad)
        std::cout << par.first << ' ' << par.second << '\n';
    std::cout << it->second + copia << '\n';
}

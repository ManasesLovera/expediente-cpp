#include <iostream>
#include <string>
#include <utility>
#include <vector>

int main() {
    std::string s(1000000, 'x');
    std::vector<std::string> v;
    v.push_back(s);             // copia un millón de caracteres
    v.push_back(std::move(s));  // mueve: solo pasa el puntero
    std::cout << v[1].size() << ' ' << s.size() << '\n';
}

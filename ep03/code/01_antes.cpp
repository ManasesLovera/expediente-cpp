#include <iostream>
#include <vector>

int main() {
    std::vector<int> v;
    v.push_back(3); v.push_back(1); v.push_back(2);
    int suma = 0;
    for (std::vector<int>::const_iterator it = v.begin();
         it != v.end(); ++it)
        suma += *it;
    std::cout << suma << '\n';
}

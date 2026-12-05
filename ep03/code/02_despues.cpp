#include <iostream>
#include <vector>

int main() {
    std::vector<int> v{3, 1, 2};
    int suma = 0;
    for (auto x : v)
        suma += x;
    std::cout << suma << '\n';
}

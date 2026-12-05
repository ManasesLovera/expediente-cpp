#include <algorithm>
#include <execution>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> v{5, 3, 9, 1, 7};

    std::sort(std::execution::par, v.begin(), v.end());

    for (int x : v) {
        std::cout << x << " ";
    }
    std::cout << "\n";
}

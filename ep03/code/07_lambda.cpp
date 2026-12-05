#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> v{7, 2, 9, 4};
    std::sort(v.begin(), v.end(),
              [](int a, int b) { return a > b; });
    int limite = 5;
    auto n = std::count_if(v.begin(), v.end(),
              [limite](int x) { return x > limite; });
    std::cout << v[0] << ' ' << n << '\n';
}

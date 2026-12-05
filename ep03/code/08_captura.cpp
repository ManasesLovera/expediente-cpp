#include <algorithm>
#include <vector>

int main() {
    std::vector<int> v{7, 2, 9, 4};
    int limite = 5;
    return std::count_if(v.begin(), v.end(),
              [](int x) { return x > limite; });
}

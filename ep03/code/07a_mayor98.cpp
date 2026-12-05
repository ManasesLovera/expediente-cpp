#include <algorithm>
#include <vector>

bool mayor(int a, int b) { return a > b; }  // lejos del uso

int main() {
    std::vector<int> v;
    v.push_back(7); v.push_back(2); v.push_back(9);
    std::sort(v.begin(), v.end(), mayor);
    return v[0] - 9;
}

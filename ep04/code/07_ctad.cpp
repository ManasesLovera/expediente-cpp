#include <iostream>
#include <utility>
#include <vector>

int main() {
    std::pair<int, double> old_way{7, 2.5};
    std::pair new_way{7, 2.5};
    std::vector numbers{1, 2, 3};

    std::cout << old_way.first + new_way.first << " "
              << numbers.size() << "\n";
}

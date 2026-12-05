#include <iostream>

namespace shop {
    namespace cart {
        namespace tax {
            double rate = 0.16;
        }
    }
}

int main() {
    std::cout << shop::cart::tax::rate << "\n";
}

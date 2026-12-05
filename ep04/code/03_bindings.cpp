#include <iostream>
#include <string>
#include <utility>

std::pair<std::string, int> best_player() {
    return {"Ana", 31};
}

int main() {
    auto [name, score] = best_player();
    std::cout << name << " scored " << score << "\n";
}

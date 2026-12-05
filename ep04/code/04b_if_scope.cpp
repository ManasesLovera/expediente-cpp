#include <map>
#include <string>

int main() {
    std::map<std::string, int> stock{{"apple", 3}};

    if (auto it = stock.find("apple"); it != stock.end()) {
        it->second = 4;
    }
    it->second = 5;
}

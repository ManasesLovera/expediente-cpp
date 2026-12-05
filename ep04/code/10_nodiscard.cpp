#include <string>

[[nodiscard]] bool save(const std::string& file) {
    return !file.empty();
}

int main() {
    save("notes.txt");
}

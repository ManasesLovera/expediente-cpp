#include <memory>

int main() {
    std::unique_ptr<int> a(new int(42));
    std::unique_ptr<int> b = a;  // ¿copiar al único dueño?
}

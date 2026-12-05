#include <iostream>
#include <memory>

int main() {
    auto p = std::make_shared<int>(42);
    {
        std::shared_ptr<int> q = p;
        std::cout << p.use_count() << '\n';  // 2 dueños
    }
    std::cout << p.use_count() << '\n';      // 1 dueño
}

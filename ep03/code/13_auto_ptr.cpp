#include <memory>

int main() {
    std::auto_ptr<int> p(new int(1));
    return *p - 1;
}

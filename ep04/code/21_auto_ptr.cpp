#include <memory>

int main() {
    std::auto_ptr<int> p(new int(7));
    return *p == 7 ? 0 : 1;
}

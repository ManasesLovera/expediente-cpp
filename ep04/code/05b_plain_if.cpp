#include <string>
#include <type_traits>

template <typename T>
std::string describe(T value) {
    if (std::is_integral_v<T>) {
        return "number " + std::to_string(value);
    } else {
        return "text " + std::string(value);
    }
}

int main() {
    describe("hello");
}

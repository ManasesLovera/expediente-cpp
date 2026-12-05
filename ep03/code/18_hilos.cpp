#include <future>
#include <iostream>
#include <mutex>
#include <thread>

int total = 0;
std::mutex m;

void suma(int n) {
    for (int i = 0; i < n; ++i) {
        std::lock_guard<std::mutex> cerrojo(m);
        ++total;
    }
}

int main() {
    std::thread t1(suma, 100000), t2(suma, 100000);
    t1.join(); t2.join();
    auto f = std::async(std::launch::async, [] { return 6 * 7; });
    std::cout << total << ' ' << f.get() << '\n';
}

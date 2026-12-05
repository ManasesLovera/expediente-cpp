#include <thread>

int main() {
    std::thread t([] {});
}   // el hilo se destruye sin join()

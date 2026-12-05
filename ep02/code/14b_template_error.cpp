template <typename T>
T mayor(T a, T b) { return a < b ? b : a; }

int main() {
    return mayor(3, 2.5);   // ¿T es int o double?
}

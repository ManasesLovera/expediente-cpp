constexpr int factorial(int n) {
    return n <= 1 ? 1 : n * factorial(n - 1);
}

static_assert(factorial(5) == 120, "mal cálculo");
int tabla[factorial(4)];  // tamaño fijado al compilar: 24

int main() { return sizeof(tabla) / sizeof(int) - 24; }

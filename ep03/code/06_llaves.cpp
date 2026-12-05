int main() {
    int a = 3.7;   // compila: a vale 3
    int b{3.7};    // con llaves: estrechamiento
    return a + b;
}

int main() {
    int* v = new int[3];
    delete v;   // deberia ser delete[]
}

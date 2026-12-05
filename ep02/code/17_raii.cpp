#include <cstdio>

class Archivo {
    std::FILE* f;
public:
    Archivo(const char* ruta) : f(std::fopen(ruta, "w")) {}
    ~Archivo() { if (f) std::fclose(f); std::puts("cerrado"); }
    void escribe(const char* s) { if (f) std::fputs(s, f); }
};

int main() {
    Archivo a("informe.txt");
    a.escribe("expediente\n");
}   // el destructor cierra el archivo

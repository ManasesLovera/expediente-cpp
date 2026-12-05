struct Figura {
    virtual double area() const { return 0; }
    virtual ~Figura() {}
};

struct Circulo final : Figura {
    double r = 1;
    double area() override { return 3.14 * r * r; }
};

int main() { Circulo c; return c.r - 1; }

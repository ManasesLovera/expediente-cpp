#include <stdio.h>

struct Pila { int datos[16]; int tope; };

void push(struct Pila *p, int v) { p->datos[p->tope++] = v; }
int  pop (struct Pila *p)        { return p->datos[--p->tope]; }

int main(void) {
    struct Pila p = { {0}, 0 };   /* nadie impide: p.tope = 99; */
    push(&p, 42);
    printf("%d\n", pop(&p));
    return 0;
}

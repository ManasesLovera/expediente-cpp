# Cheat sheet — Expediente C++ #02 "Las piezas del lenguaje"

Todos los ejemplos están en `code/` y se compilan con `code/compila.sh`
(`g++ -std=c++98 -Wall -Wextra -pedantic`). Las salidas reales están en `code/salidas/`.

## Compilar y enlazar

```bash
g++ -std=c++98 -Wall -Wextra -pedantic 02_hola.cpp -o 02_hola
```

| Etapa | Qué hace | Error típico |
| --- | --- | --- |
| Preprocesador | resuelve `#include`, `#define` | archivo de cabecera no encontrado |
| Compilador | cada `.cpp` a código objeto `.o` | errores de sintaxis y de tipos |
| Enlazador | une los `.o` y bibliotecas en un ejecutable | `undefined reference to ...` (falta una definición) |

- `main` es el punto de entrada. Si llega al final sin `return`, equivale a `return 0;`.
- Detectar fugas: `g++ -g -fsanitize=address prog.cpp` (ver `salidas/01_fuga_asan.log`).

## Tipos y operadores

| Tipo | Uso | Ojo |
| --- | --- | --- |
| `int`, `long` | enteros | `7 / 2` es `3` (división entera) |
| `double` | decimales | `7 / 2.0` es `3.5` |
| `bool` | `true` / `false` | estandarizado en C++98 |
| `char` | un carácter | |

- Control de flujo heredado de C: `if`, `for`, `while`, `do`, `switch`.
- `%` es el resto de la división entera.

## Funciones y sobrecarga

- Mismo nombre, parámetros distintos: `area(double)` y `area(double, double)`.
- Error típico: llamada ambigua cuando ninguna conversión gana (`imprime(5)` con `long` y `double`).

## Memoria

| Pieza | Sintaxis | Idea |
| --- | --- | --- |
| Array | `int v[3];` | elementos contiguos del mismo tipo |
| Puntero | `int* p = &x; *p` | guarda una dirección |
| Referencia | `void f(int& r)` | otro nombre para una variable existente |
| `const` | `const int limite = 10;` | el compilador impide modificarla |
| Memoria dinámica | `new T` / `delete p` | un objeto |
| Arrays dinámicos | `new T[n]` / `delete[] p` | mezclar formas es comportamiento indefinido |

## Clases

- Constructor: prepara el objeto. Lista de inicialización: `Cuadrado(double l) : lado(l) {}`.
- Destructor `~Clase()`: se ejecuta automáticamente al destruirse el objeto.
- Herencia: `class Cuadrado : public Figura`.
- Polimorfismo: `virtual` en la base. Sin `virtual`, la llamada se resuelve por el tipo estático.
- Si se borra un derivado a través de un puntero a la base, el destructor de la base debe ser `virtual`.

## Namespaces, excepciones y templates

- La biblioteca estándar vive en `std`: `std::cout`, `std::vector`, `std::string`.
- `throw` lanza; `try { ... } catch (const std::exception& e) { ... }` atrapa por referencia constante.
- `template <typename T> T mayor(T a, T b)`: una definición, muchas versiones.
- La deducción de `T` no convierte: `mayor(3, 2.5)` no compila (`int` frente a `double`).

## STL (C++98)

| Contenedores | Iteradores | Algoritmos (`<algorithm>`) |
| --- | --- | --- |
| `vector`, `list`, `deque` | `begin()`, `end()` | `sort`, `find`, `copy` |
| `set`, `map`, `multiset`, `multimap` | `iterator`, `const_iterator` | `count`, `for_each`, `reverse` |

## RAII

- El constructor adquiere el recurso; el destructor lo libera.
- Funciona con memoria, archivos, locks, sockets…
- Ejemplo: `17_raii.cpp` cierra el archivo sin llamada explícita.

## C++98 y C++03

| Versión | Documento | Qué aportó |
| --- | --- | --- |
| C++98 | ISO/IEC 14882:1998 | primer estándar: RTTI, casts nuevos, `bool`, `mutable`, plantillas miembro; `string`, iostreams, STL, `auto_ptr`, `bitset`, `valarray`, `complex` |
| C++03 | ISO/IEC 14882:2003 | revisión menor (casi un corrigendum técnico): inicialización por valor, 92 defectos del núcleo y 125 de la biblioteca corregidos |

## Dolores que resolvió C++11 (episodio 3)

| En C++98 | Desde C++11 |
| --- | --- |
| `std::vector<int>::iterator it = v.begin();` | `auto it = v.begin();` |
| `vector<vector<int> >` (con espacio) | `vector<vector<int>>` |
| `auto_ptr` | `unique_ptr`, `shared_ptr` (`auto_ptr` obsoleto en C++11, eliminado en C++17) |
| sin hilos en la biblioteca | `std::thread` |

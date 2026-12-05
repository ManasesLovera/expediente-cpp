# FUENTES — Expediente C++ #03 "El renacimiento: nace el C++ moderno"

Consultadas el 2026-12-05. Solo se incluyen en el guion datos confirmados en estas páginas o en la salida
real del compilador.

## Fuentes

| ID | Fuente | URL |
| --- | --- | --- |
| F1 | cppreference — History of C++ | <https://en.cppreference.com/w/cpp/language/history> |
| F2 | cppreference — C++11 | <https://en.cppreference.com/w/cpp/11> |
| F3 | cppreference — C++14 | <https://en.cppreference.com/w/cpp/14> |
| F4 | Bjarne Stroustrup — C++11 FAQ | <https://www.stroustrup.com/C++11FAQ.html> |
| F5 | cppreference — std::auto_ptr | <https://en.cppreference.com/w/cpp/memory/auto_ptr> |
| F6 | cppreference — std::make_unique | <https://en.cppreference.com/w/cpp/memory/unique_ptr/make_unique> |
| F7 | Compilación y ejecución propias: GCC 15.2.0 (Ubuntu), `-std=c++03/11/14 -Wall -Wextra -pedantic` | `code/` y `code/salidas/` |
| F8 | cppreference — std::move | <https://en.cppreference.com/w/cpp/utility/move> |
| F9 | cppreference — std::thread::~thread | <https://en.cppreference.com/w/cpp/thread/thread/~thread> |
| F10 | cppreference — constexpr specifier | <https://en.cppreference.com/w/cpp/language/constexpr> |
| F11 | cppreference — List-initialization | <https://en.cppreference.com/w/cpp/language/list_initialization> |
| F12 | cppreference — NULL | <https://en.cppreference.com/w/cpp/types/NULL> |

## Afirmación → fuente

| Escena | Afirmación | Fuente |
| --- | --- | --- |
| 1 | `01_antes.cpp` (C++03) y `02_despues.cpp` (C++11) imprimen 6 | F7 (`01_antes.log`, `02_despues.log`) |
| 1 | `02_despues.cpp` compilado con `-std=c++03` falla ("in C++98 'v' must be initialized by constructor") | F7 (`02_despues_cxx03.log`) |
| 2 | "C++0x" fue el nombre previo; se esperaba publicarlo antes de 2010 | F2, F4 |
| 2 | C++11 aprobado por ISO en agosto de 2011 (12 de agosto; votación 21-0); ISO/IEC 14882:2011 | F2, F4, F1 |
| 2 | 13 años después de C++98 (1998 → 2011) | F1 |
| 2 | "Surprisingly, C++11 feels like a new language" (cita breve, traducción propia) | F4 |
| 3 | `auto` y `decltype`, range-for, `nullptr`, scoped enums (`enum class`), list initialization son de C++11 | F2, F4 |
| 3 | `03_auto.cpp` imprime "Ana 31 / Luis 27 / 31" | F7 (`03_auto.log`) |
| 3 | `NULL` es una constante de puntero nulo definida por la implementación | F12 |
| 3 | `f(NULL)` con `f(int)` y `f(const char*)`: "call of overloaded 'f(NULL)' is ambiguous" (GCC) | F7 (`04_nullptr.log`) |
| 3 | `enum class` no se convierte solo a `int`; `05_enum.cpp` imprime "0 1" | F7 (`05_enum.log`) |
| 3 | La inicialización con llaves prohíbe conversiones con estrechamiento; `int b{3.7}`: "narrowing conversion" | F11, F7 (`06_llaves.log`) |
| 4 | Expresiones lambda: C++11 | F2 |
| 4 | `07_lambda.cpp` imprime "9 2" | F7 (`07_lambda.log`) |
| 4 | Sin captura: "'limite' is not captured" | F7 (`08_captura.log`) |
| 5 | Referencias rvalue, constructores y asignación de movimiento: C++11 | F2 |
| 5 | `09_move.cpp` imprime "1000000 0" | F7 (`09_move.log`) |
| 5 | Objetos de la biblioteca movidos quedan en un estado "válido pero no especificado" | F8 |
| 6 | `std::unique_ptr`, `std::shared_ptr`: C++11 | F2, F5 (navegación de cppreference) |
| 6 | `10_unique.cpp` imprime "a vacío / cerrado" | F7 (`10_unique.log`) |
| 6 | Copiar `unique_ptr`: "use of deleted function" | F7 (`11_unique_copia.log`) |
| 6 | `12_shared.cpp` imprime 2 y luego 1 | F7 (`12_shared.log`) |
| 6 | `auto_ptr`: al copiarse transfiere la propiedad; obsoleto en C++11, eliminado en C++17 | F5 |
| 6 | GCC avisa: "'auto_ptr' is deprecated: use 'std::unique_ptr' instead" | F7 (`13_auto_ptr.log`) |
| 7 | `constexpr`, `final` y `override`, plantillas variádicas, `static_assert`: C++11 | F2 |
| 7 | En C++11 el cuerpo de una función `constexpr` debe tener exactamente un `return` (relajado en C++14) | F10 |
| 7 | `14_constexpr.cpp` compila y sale con 0 (static_assert y tamaño 24) | F7 (`14_constexpr.log`) |
| 7 | Falta `const`: "marked 'override', but does not override" | F7 (`15_override.log`) |
| 7 | `16_variadic.cpp` imprime "1 dos 3.5 c" | F7 (`16_variadic.log`) |
| 8 | `<array>`, `<unordered_map>`, biblioteca de hilos (`<thread>`, `<mutex>`, `<future>`): C++11 | F2, F4 |
| 8 | `17_biblioteca.cpp` imprime "3 75"; `18_hilos.cpp` imprime "200000 42" | F7 |
| 8 | Destruir un `std::thread` unible llama a `std::terminate` | F9 |
| 8 | `19_sin_join.cpp`: "terminate called without an active exception", código 134 | F7 (`19_sin_join.log`) |
| 9 | C++14 aprobado en agosto de 2014 (3 años después de C++11) | F3, F1 |
| 9 | C++14: lambdas genéricas, deducción del tipo de retorno, `std::make_unique`, `constexpr` relajado, literales binarios, separador de dígitos, plantillas de variables | F3, F6 |
| 9 | `20_cpp14.cpp` con `-std=c++14` imprime "20 2.5 10 3.14159 1000000" | F7 (`20_cpp14.log`) |
| 9 | Con `-std=c++11`: errores (retorno deducido, constexpr con bucle, `auto` en lambda, `make_unique`, separador de dígitos) y avisos (literal binario, plantilla de variable) | F7 (`20_cpp14_cxx11.log`) |

## Descartado

- Fecha de publicación de ISO/IEC 14882:2011 y 14882:2014 en iso.org: las páginas devolvieron 403; se usa la
  aprobación (agosto) documentada en cppreference y en el FAQ de Stroustrup.
- Lista de novedades de C++17 para el gancho final: no se verificó en este episodio; el cierre solo anuncia
  "C++17".
- "El código de C++98 sigue compilando en C++11": no es cierto en todos los casos (p. ej. `auto_ptr` eliminado en
  C++17); se omitió.
- Cita completa de Stroustrup: en pantalla solo va la primera parte de la frase, por brevedad.

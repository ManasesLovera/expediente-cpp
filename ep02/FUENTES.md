# FUENTES — Expediente C++ #02 "Las piezas del lenguaje"

Consultadas el 2026-12-05. Solo se incluyen en el guion datos confirmados en estas páginas o en la salida
real del compilador.

## Fuentes

| ID | Fuente | URL |
| --- | --- | --- |
| F1 | cppreference — History of C++ | <https://en.cppreference.com/w/cpp/language/history> |
| F2 | B. Stroustrup, "Evolving a language in and for the real world: C++ 1991–2006" (HOPL-III) | <https://www.stroustrup.com/hopl-almost-final.pdf> |
| F3 | cppreference — Main function | <https://en.cppreference.com/w/cpp/language/main_function> |
| F4 | Bjarne Stroustrup — C++ Style and Technique FAQ (RAII y excepciones) | <https://www.stroustrup.com/bs_faq2.html> |
| F5 | cppreference — std::auto_ptr | <https://en.cppreference.com/w/cpp/memory/auto_ptr> |
| F6 | cppreference — Value-initialization | <https://en.cppreference.com/w/cpp/language/value_initialization> |
| F7 | Compilación y ejecución propias: GCC 15.2.0 (Ubuntu), `-std=c++98 -Wall -Wextra -pedantic` | `code/` y `code/salidas/` |
| F8 | cppreference — Phases of translation | <https://en.cppreference.com/w/cpp/language/translation_phases> |
| F9 | cppreference — delete expression | <https://en.cppreference.com/w/cpp/language/delete> |
| F10 | cppreference — Destructors (destructores virtuales) | <https://en.cppreference.com/w/cpp/language/destructor> |
| F11 | cppreference — std::thread | <https://en.cppreference.com/w/cpp/thread/thread> |
| F12 | D. Vandevoorde, N1757 "Right Angle Brackets" (2005) | <https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2005/n1757.html> |

## Afirmación → fuente

| Escena | Afirmación | Fuente |
| --- | --- | --- |
| 1 | `01_fuga.cpp` compila sin avisos, imprime 42, sale con 0; ASan detecta 4000 bytes perdidos | F7 (`salidas/01_fuga.log`, `01_fuga_asan.log`) |
| 2 | Si `main` llega al final sin `return`, equivale a `return 0;` | F3 |
| 2 | Las unidades de traducción se traducen por separado y luego se enlazan (fase 9: enlace) | F8 |
| 2 | Función declarada y no definida: error del enlazador "undefined reference to `doble(int)`" | F7 (`03_enlace.log`) |
| 3 | `double d = 7 / 2;` vale 3; `a / 2.0` vale 3.5; el bucle imprime 0 y 2 | F7 (`04_tipos.log`) |
| 3 | Sobrecarga `area(double)` / `area(double, double)` imprime `3.14159 6` | F7 (`05_sobrecarga.log`) |
| 3 | `imprime(5)` con `long` y `double`: "call of overloaded ... is ambiguous" | F7 (`06_ambigua.log`) |
| 4 | Referencia: `suma_uno(x)` modifica `x`; el programa imprime 42 | F7 (`07_memoria.log`) |
| 4 | `const`: "assignment of read-only variable 'limite'" | F7 (`08_const.log`) |
| 4 | `delete` sobre memoria de `new[]` es comportamiento indefinido | F9 |
| 4 | GCC avisa `-Wmismatched-new-delete` y aun así compila | F7 (`09_delete.log`) |
| 5 | Los destructores estuvieron entre las primeras funcionalidades de C with Classes, en 1980 | F2 §5.3 |
| 5 | Polimorfismo con `virtual`: imprime 9; sin `virtual` imprime 0 | F7 (`10_clases.log`, `11_sin_virtual.log`) |
| 5 | Borrar un derivado por puntero a la base sin destructor virtual es comportamiento indefinido | F10 |
| 6 | `cout` sin `std::`: "'cout' was not declared in this scope; did you mean 'std::cout'?" | F7 (`12_namespace.log`) |
| 6 | Excepción atrapada: imprime "error: division por cero" | F7 (`13_excepciones.log`) |
| 6 | Template `mayor` imprime `7 2.5 eva`; `mayor(3, 2.5)`: "deduced conflicting types for parameter 'T'" | F7 (`14_template.log`, `14b_template_error.log`) |
| 6 | Instanciación de templates como fase de traducción | F8 (fase 8) |
| 7 | STL creada por Alex Stepanov; votación del comité en 1994, San Diego | F2 §4.1 y tabla de decisiones |
| 7 | Contenedores, iteradores, algoritmos y objetos función basados en la STL entran en C++98 | F1 |
| 7 | `15_stl.cpp` imprime `7 19 42` | F7 (`15_stl.log`) |
| 8 | Stroustrup "(clumsily) named" la técnica "resource acquisition is initialization" (RAII) | F2 §5.3 |
| 8 | El constructor adquiere recursos, el destructor los libera, también cuando hay excepciones | F4 |
| 8 | `17_raii.cpp` imprime "cerrado" sin llamada explícita | F7 (`17_raii.log`) |
| 9 | Comité ANSI fundado en 1990; comité ISO en 1991 | F1 |
| 9 | Estándar ISO de C++ ratificado en 1998 (votación final del comité en 1997) | F2, F1 (ISO/IEC 14882:1998) |
| 9 | 1998: 3.ª edición de "The C++ Programming Language"; 1999: miembros del comité fundan Boost | F1 |
| 9 | Novedades de C++98: RTTI, operadores de conversión, `bool`, `mutable`, plantillas miembro…; biblioteca: string, iostreams, STL | F1 |
| 9 | C++03 (ISO/IEC 14882:2003): revisión menor, casi un corrigendum técnico; define la inicialización por valor; 92 defectos del núcleo y 125 de la biblioteca | F1, F6 |
| 10 | `vector<vector<int>>` falla en C++98 ("'>>' should be '> >'") y compila con `-std=c++11` | F7 (`16_mayor_mayor.log`, `16_mayor_mayor_cxx11.log`), F12 |
| 10 | `auto_ptr`: obsoleto en C++11, eliminado en C++17 | F5 |
| 10 | `std::thread` existe desde C++11 | F11 |

## Descartado

- "La STL se aceptó en julio de 1994 en Waterloo": HOPL-III registra la votación de 1994 en San Diego; se usa solo
  lo que dice HOPL-III.
- "`auto_ptr` tenía demasiados problemas": juicio no respaldado textualmente por las fuentes consultadas; el guion
  solo dice cuándo se declaró obsoleto y cuándo se eliminó.
- "Una referencia no se puede reasignar": cierto, pero no se encontró la frase en las fuentes descargadas; se omitió.
- "`std::vector` es contiguo desde C++03": aparece en la lista de defectos de C++03 (LWG 69) pero no se verificó el
  texto del defecto; se omitió.
- La fecha exacta de publicación de ISO/IEC 14882:1998 (día y mes): no se verificó en iso.org; solo se usa el año.

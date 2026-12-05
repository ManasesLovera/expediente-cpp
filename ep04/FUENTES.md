# FUENTES — Expediente C++ #04 "C++17: menos ceremonia"

Consultadas el 2026-12-05. Solo se incluyen en el guion datos confirmados en estas páginas o en la salida
real del compilador.

## Fuentes

| ID | Fuente | URL |
| --- | --- | --- |
| F1 | cppreference — C++17 ("The standard was published in December 2017") | <https://en.cppreference.com/w/cpp/17> |
| F2 | cppreference — C++17: listas de novedades, "Removed features" y "Deprecated features"; `if` (init-statement y constexpr if) | <https://en.cppreference.com/w/cpp/17>, <https://en.cppreference.com/w/cpp/language/if> |
| F3 | cppreference — Structured binding declaration (since C++17) | <https://en.cppreference.com/w/cpp/language/structured_binding> |
| F4 | cppreference — History of C++ (C++17 = ISO/IEC 14882:2017; borrador final n4659) | <https://en.cppreference.com/w/cpp/language/history> |
| F5 | cppreference — Fold expressions (since C++17): "Reduces (folds) a pack over a binary operator" | <https://en.cppreference.com/w/cpp/language/fold> |
| F6 | cppreference — Class template argument deduction (CTAD) (since C++17) | <https://en.cppreference.com/w/cpp/language/class_template_argument_deduction> |
| F7 | Compilación y ejecución propias: GCC 15.2.0 (Ubuntu 15.2.0-16ubuntu1), `-std=c++14/17 -Wall -Wextra -pedantic` | `code/` y `code/salidas/` |
| F8 | cppreference — C++ attribute: nodiscard (since C++17) | <https://en.cppreference.com/w/cpp/language/attributes/nodiscard> |
| F9 | cppreference — Copy elision: desde C++17 el prvalue "is constructed directly into the storage of its final destination"; "need not have an accessible copy/move constructor at all" | <https://en.cppreference.com/w/cpp/language/copy_elision> |
| F10 | cppreference — std::optional: "a value that may or may not be present" | <https://en.cppreference.com/w/cpp/utility/optional> |
| F11 | cppreference — std::variant: "a type-safe union" | <https://en.cppreference.com/w/cpp/utility/variant> |
| F12 | cppreference — std::any: "a type-safe container for single values of any copy constructible type" | <https://en.cppreference.com/w/cpp/utility/any> |
| F13 | cppreference — std::basic_string_view: "the programmer's responsibility to ensure that std::string_view does not outlive the pointed-to character array" | <https://en.cppreference.com/w/cpp/string/basic_string_view> |
| F14 | cppreference — Filesystem library: "originally developed as boost.filesystem, was published as the technical specification ISO/IEC TS 18822:2015, and finally merged to ISO C++ as of C++17" | <https://en.cppreference.com/w/cpp/filesystem> |
| F15 | cppreference — execution policies `seq`, `par`, `par_unseq` (since C++17), cabecera `<execution>` | <https://en.cppreference.com/w/cpp/algorithm/execution_policy_tag_t> |
| F16 | libstdc++ de GCC 15 instalado: `/usr/include/x86_64-linux-gnu/c++/15/bits/c++config.h`, línea 937: `_GLIBCXX_USE_TBB_PAR_BACKEND __has_include(<tbb/tbb.h>)`; sin TBB se usa el backend serie (`pstl/parallel_backend.h`). TBB no está instalado (`/usr/include/tbb` no existe) | archivo local |
| F17 | cppreference — C++20: "major features (concepts, modules, coroutines, and ranges)" | <https://en.cppreference.com/w/cpp/20> |

## Afirmación → fuente

| Escena | Afirmación | Fuente |
| --- | --- | --- |
| 1 | `01_before.cpp` (C++14) y `02_after.cpp` (C++17) imprimen lo mismo (`pear: 5`, `apple = 3`, `pear = 5`) | F7 (`01_before.log`, `02_after.log`) |
| 1 | `02_after.cpp` compilado como C++14: avisos "only available with -std=c++17" | F7 (`02_after_cxx14.log`) |
| 1 | C++17 se publicó en diciembre de 2017 (ISO/IEC 14882:2017) | F1, F4 |
| 2 | Los structured bindings dan nombre a los elementos del inicializador | F3, F7 (`03_bindings.log`) |
| 2 | Tres nombres para un `pair` (dos elementos): error "3 names provided for structured binding" | F7 (`03b_bindings_count.log`) |
| 2 | `if` con inicializador (init-statement, desde C++17) | F2, F7 (`04_if_init.log`) |
| 2 | Usar `it` fuera del `if`: "'it' was not declared in this scope" | F7 (`04b_if_scope.log`) |
| 2 | Con `if` normal la plantilla instancia las dos ramas: `to_string(const char*&)` no existe | F7 (`05b_plain_if.log`) |
| 2 | `if constexpr` descarta la rama que no se cumple | F2 (página `if`), F7 (`05_if_constexpr.log`) |
| 3 | La suma variádica en C++14 se escribe recursiva; en C++17 con `(values + ...)`; ambas dan 10 | F5, F7 (`06a_sum14.log`, `06_fold.log`) |
| 3 | CTAD deduce los argumentos de plantilla del inicializador | F6, F7 (`07_ctad.log`) |
| 3 | `std::vector names{"Ana", "Luis"}` deduce `const char*`; `names[0].size()` no compila | F7 (`07b_ctad_trap.log`) |
| 4 | Variable definida en un header incluido por dos `.cpp`: "multiple definition of `max_users'" | F7 (`08_inline_old.log`) |
| 4 | Con `inline` (C++17) compila y comparten la variable (`max users: 101`) | F2, F7 (`08_inline_new.log`) |
| 4 | Namespaces anidados `a::b::c` (C++17) | F2, F7 (`09_namespace.log`) |
| 4 | `[[nodiscard]]`: aviso al ignorar el valor devuelto | F8, F7 (`10_nodiscard.log`) |
| 4 | Atributos nuevos de C++17: `[[fallthrough]]`, `[[maybe_unused]]`, `[[nodiscard]]` | F2 |
| 4 | Tipo sin copia ni movimiento: devolverlo falla en C++14 ("use of deleted function") y compila en C++17 | F9, F7 (`11_elision_cxx14.log`, `11_elision.log`) |
| 5 | `optional`, `nullopt`, `value_or` | F10, F7 (`12_optional.log`) |
| 5 | `variant` con el tipo equivocado lanza `bad_variant_access` ("std::get: wrong index for variant") | F11, F7 (`13_variant.log`) |
| 5 | `any` guarda un valor de (casi) cualquier tipo; `any_cast` con el tipo exacto | F12, F7 (`14_any.log`) |
| 5 | `string_view` no copia: `count_spaces` recibe `string` o literal | F13, F7 (`15_string_view.log`) |
| 5 | `string_view` de un `string` temporal: compila sin avisos; AddressSanitizer: heap-use-after-free | F13, F7 (`16_dangling.log`) |
| 6 | `filesystem` viene de Boost.Filesystem, pasó por ISO/IEC TS 18822:2015 y entró en C++17 | F14 |
| 6 | El programa crea `report/notes.txt` y lista `"notes.txt" 5 bytes` | F7 (`17_filesystem.log`) |
| 6 | Políticas de ejecución `seq`, `par`, `par_unseq` (C++17) | F15 |
| 6 | Con GCC sin TBB, `std::sort(std::execution::par, …)` compila y ordena, con backend serie (un hilo) | F16, F7 (`18_parallel.log`) |
| 7 | Eliminados en C++17: `auto_ptr`, `register`, trígrafos, `random_shuffle`, incremento de `bool`, especificación dinámica de excepciones (entre otros) | F2 |
| 7 | `bool++`: aviso de obsoleto en C++14, error en C++17 | F7 (`19_bool_inc_cxx14.log`, `19_bool_inc.log`) |
| 7 | GCC 15 acepta `register` (aviso `-Wregister`) y `auto_ptr` (aviso deprecated) con `-std=c++17` | F7 (`20_register.log`, `21_auto_ptr.log`) |
| 7 | Obsoletos en C++17: `std::iterator`, `std::result_of`, `<codecvt>` (entre otros) | F2 |
| 8 | C++20: conceptos, módulos, corrutinas y rangos | F17 |

## Descartado

| Idea | Motivo |
| --- | --- |
| `switch` con inicializador en el guion | Se quitó para acortar; la página `if` verificada no cubre `switch` |
| "C++20 es la versión más grande desde C++11" | Juicio de valor; cppreference solo dice "major version" |
| Algoritmos paralelos más rápidos en esta máquina | Sin TBB el backend es serie; no se midió ni se afirma mejora |
| `std::byte`, `std::clamp`, `to_chars`, `scoped_lock`, `std::pmr` | Existen (F2) pero no caben con explicación para principiantes; van en `cheatsheet.md` |
| Herb Sutter / historia del comité para C++17 | No verificado en fuente primaria en esta sesión |

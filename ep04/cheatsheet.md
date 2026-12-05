# Cheat sheet — Expediente C++ #04 "C++17: menos ceremonia"

Todo el código de esta hoja está en `code/` y se compiló con GCC 15.2.0
(`g++ -std=c++17 -Wall -Wextra -pedantic`); las salidas reales están en `code/salidas/`.
C++17 se publicó en diciembre de 2017 como ISO/IEC 14882:2017.

## Lenguaje

| Novedad | Para qué sirve | Ejemplo (archivo) | Error común |
| --- | --- | --- | --- |
| Structured bindings | Ponerle nombre a cada pieza de un `pair`, `tuple`, `struct` o arreglo | `auto [name, score] = best_player();` (`03_bindings.cpp`) | Pedir más nombres que piezas: "3 names provided" (`03b`) |
| `if` / `switch` con inicializador | Crear una variable que solo vive dentro del `if` | `if (auto it = stock.find("apple"); it != stock.end())` (`04_if_init.cpp`) | Usarla después del `if`: "not declared in this scope" (`04b`) |
| `if constexpr` | Elegir una rama al compilar; la otra se descarta | `05_if_constexpr.cpp` | Con `if` normal se compilan las dos ramas (`05b`) |
| Fold expressions | Aplicar un operador a todos los argumentos de una plantilla variádica | `return (values + ...);` (`06_fold.cpp`) | En C++14 había que recurrir a recursión (`06a`) |
| CTAD | El compilador deduce los argumentos de una plantilla de clase | `std::pair new_way{7, 2.5};` (`07_ctad.cpp`) | `std::vector names{"Ana", "Luis"}` es `vector<const char*>` (`07b`) |
| Variables `inline` | Definir una variable en un header sin "multiple definition" | `inline int max_users = 100;` (`08_inline/`) | Sin `inline`: el enlazador falla (`08_inline_old.log`) |
| Namespaces anidados | Abrir `a::b::c` en una línea | `namespace shop::cart::tax {` (`09_namespace.cpp`) | — |
| `[[nodiscard]]`, `[[maybe_unused]]`, `[[fallthrough]]` | Notas para el compilador | `10_nodiscard.cpp`, `11_elision.cpp` | Ignorar el valor de una función `nodiscard`: aviso |
| Copy elision garantizada | Devolver por valor tipos que no se pueden copiar ni mover | `return Ticket{};` (`11_elision.cpp`) | En C++14: "use of deleted function" (`11_elision_cxx14.log`) |

Otras novedades de lenguaje de C++17 (no están en el video): lambdas `constexpr`, captura de `*this`, `noexcept`
como parte del tipo, nuevo orden de evaluación, parámetros de plantilla `auto`, literales `u8` de carácter,
`__has_include`.

## Biblioteca

| Novedad | Para qué sirve | Archivo |
| --- | --- | --- |
| `std::optional<T>` | Un valor que puede estar o no (`std::nullopt`, `value_or`) | `12_optional.cpp` |
| `std::variant<A, B>` | Una cosa de una lista cerrada de tipos; `std::get` con el tipo equivocado lanza `bad_variant_access` | `13_variant.cpp` |
| `std::any` | Un valor de casi cualquier tipo; se saca con `any_cast` y el tipo exacto | `14_any.cpp` |
| `std::string_view` | Mirar un texto sin copiarlo; **no es dueño**: el texto debe vivir más que la vista | `15_string_view.cpp`, `16_dangling.cpp` |
| `std::filesystem` | Carpetas, archivos, rutas y tamaños de forma portable (viene de Boost.Filesystem e ISO/IEC TS 18822:2015) | `17_filesystem.cpp` |
| Algoritmos paralelos | Primer argumento `std::execution::seq`, `par` o `par_unseq` | `18_parallel.cpp` |

Otras (no están en el video): `std::byte`, `std::apply`, `std::make_from_tuple`, `std::as_const`, `std::not_fn`,
`std::clamp`, `std::gcd`/`std::lcm`, `std::reduce`, `std::inclusive_scan`/`exclusive_scan`,
`std::to_chars`/`std::from_chars`, `std::scoped_lock`, `std::pmr`, funciones matemáticas especiales.

### `string_view` colgante, paso a paso

`16_dangling.cpp` compila sin avisos con `-Wall -Wextra -pedantic`. Con `-fsanitize=address -g`, la ejecución
termina en `heap-use-after-free`: `make_greeting()` devuelve un `std::string` temporal que se destruye al
terminar la declaración, y `view` queda apuntando a memoria liberada. Solución: guardar el `std::string` en una
variable que viva más que la vista.

### Algoritmos paralelos con GCC

`par` es un permiso, no una orden. La libstdc++ de GCC 15 usa Intel TBB como backend paralelo **solo si encuentra
`<tbb/tbb.h>`** (`bits/c++config.h`, línea 937). En esta máquina TBB no está instalada: `18_parallel.cpp` compila,
enlaza y ordena bien, pero con el backend serie (un hilo). Para paralelismo real hace falta instalar TBB
(por ejemplo, el paquete de desarrollo de oneTBB) y enlazar con `-ltbb`; mide antes de asumir que es más rápido.

## Eliminado en C++17

`std::auto_ptr`, function objects obsoletos (`bind1st`, `ptr_fun`…), `std::random_shuffle`, `std::unexpected`,
alias obsoletos de iostream, trígrafos, la palabra `register`, el incremento de `bool` y la especificación
dinámica de excepciones (`throw(int)`).

Con GCC 15 y `-std=c++17`:

| Código | Resultado | Log |
| --- | --- | --- |
| `bool ready = false; ready++;` | error ("forbidden in C++17"); en C++14 solo era aviso | `19_bool_inc.log`, `19_bool_inc_cxx14.log` |
| `register int counter = 0;` | aviso `-Wregister` (compila) | `20_register.log` |
| `std::auto_ptr<int>` | aviso de obsoleto (compila) | `21_auto_ptr.log` |

## Obsoleto en C++17

`std::iterator`, `std::raw_storage_iterator`, `std::get_temporary_buffer`, `std::is_literal_type`,
`std::result_of` y toda la cabecera `<codecvt>`.

## Fuentes

Ver `FUENTES.md` (cppreference: C++17, cada característica, copy elision, string_view, filesystem, execution
policies; salidas propias de GCC).

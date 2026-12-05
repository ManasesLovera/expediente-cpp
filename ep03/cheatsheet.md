# Cheat sheet — Expediente C++ #03: C++11 y C++14

Todo el código está en `code/` y se compiló con GCC 15.2.0 y `-Wall -Wextra -pedantic`
(`code/compila.sh`). Las salidas reales están en `code/salidas/`. Fuentes en `FUENTES.md`.

## Cronología

| Estándar | Nombre oficial | Aprobación | Notas |
| --- | --- | --- | --- |
| C++98 | ISO/IEC 14882:1998 | 1998 | primer estándar |
| C++03 | ISO/IEC 14882:2003 | 2003 | corrección técnica |
| C++11 | ISO/IEC 14882:2011 | agosto de 2011 | antes llamado "C++0x" |
| C++14 | ISO/IEC 14882:2014 | agosto de 2014 | completa C++11 |

## C++11: escribir menos y decir más

| Novedad | Problema que resuelve | Sintaxis | Error típico |
| --- | --- | --- | --- |
| `auto` | tipos largos repetidos | `auto it = m.find(k);` | `auto x = {1};` deduce `std::initializer_list<int>` |
| `decltype` | nombrar el tipo de una expresión | `decltype(it->second) v = 0;` | creer que evalúa la expresión (no lo hace) |
| for de rango | iteradores a mano | `for (const auto& x : v)` | copiar cada elemento con `auto x` en objetos grandes |
| `nullptr` | `NULL` es un entero disfrazado | `f(nullptr);` | `f(NULL)` ambiguo con `f(int)` / `f(char*)` (`04_nullptr.log`) |
| `enum class` | nombres que chocan y conversiones implícitas | `enum class Estado { rojo };` | esperar conversión a `int` sin `static_cast` |
| llaves `{}` | sintaxis de inicialización dispersa | `std::vector<int> v{3, 1, 2};` | estrechamiento: `int b{3.7};` es error (`06_llaves.log`) |

## C++11: lambdas

```cpp
auto n = std::count_if(v.begin(), v.end(),
          [limite](int x) { return x > limite; });
```

| Captura | Significado |
| --- | --- |
| `[]` | nada del entorno |
| `[x]` | `x` por valor (copia) |
| `[&x]` | `x` por referencia |
| `[=]` / `[&]` | todo lo usado, por valor / por referencia |

Error típico: olvidar la captura → `'limite' is not captured` (`08_captura.log`). Otro, que no
se muestra en el video: capturar por referencia una variable local y usar la lambda cuando la
variable ya no existe.

## C++11: mover en vez de copiar

- `T&&` es una referencia a rvalue: se enlaza a valores temporales.
- `std::move(x)` no mueve nada: convierte `x` en un rvalue para que se elija el constructor o la
  asignación de movimiento.
- Un objeto de la biblioteca movido queda en un estado válido pero no especificado: asígnale un
  valor nuevo antes de leerlo.
- Regla de cinco: si defines destructor, copia o movimiento, revisa los cinco miembros especiales.

## C++11: punteros inteligentes

| Tipo | Dueños | Copiar | Cuándo usarlo |
| --- | --- | --- | --- |
| `std::unique_ptr<T>` | uno | no (solo mover) | por defecto |
| `std::shared_ptr<T>` | varios (cuenta de referencias) | sí | propiedad realmente compartida |
| `std::weak_ptr<T>` | ninguno (observa) | sí | romper ciclos de `shared_ptr` |
| `std::auto_ptr<T>` | uno, pero "copia robando" | sí (transfiere) | nunca: obsoleto en C++11, eliminado en C++17 |

Error típico: copiar un `unique_ptr` → `use of deleted function` (`11_unique_copia.log`).

## C++11: trabajo en compilación

- `constexpr`: en C++11 el cuerpo es un solo `return` (más `static_assert`, `typedef`, `using`).
- `static_assert(cond, "mensaje")`: comprobación al compilar.
- `override`: el compilador confirma que redefines una función virtual; detecta firmas que no
  coinciden, como el `const` olvidado de `15_override.cpp`.
- `final`: impide heredar de una clase o redefinir una función virtual.
- Plantillas variádicas: `template <typename T, typename... Resto>` y expansión `resto...`.

## C++11: biblioteca

| Cabecera | Para qué |
| --- | --- |
| `<array>` | arreglo de tamaño fijo con interfaz de contenedor |
| `<unordered_map>` / `<unordered_set>` | tablas hash (sin orden) |
| `<thread>` | hilos; llama a `join()` o `detach()` antes de destruirlos |
| `<mutex>` | `std::mutex` y `std::lock_guard` (RAII para el cerrojo) |
| `<future>` | `std::async`, `std::future`, `std::promise` |
| `<memory>` | `unique_ptr`, `shared_ptr`, `weak_ptr`, `make_shared` |

Error típico: destruir un `std::thread` sin `join()` → `std::terminate` ("terminate called without
an active exception", `19_sin_join.log`). Compila con `-pthread`.

## C++14

| Novedad | Ejemplo (`20_cpp14.cpp`) | Con `-std=c++11` |
| --- | --- | --- |
| lambdas genéricas | `[](auto a, auto b) { ... }` | error |
| deducción del tipo de retorno | `auto doble(int x) { return x * 2; }` | error |
| `std::make_unique` | `std::make_unique<int>(0b1010)` | error: no existe |
| `constexpr` relajado | bucles y variables locales | error |
| literales binarios | `0b1010` | aviso (extensión de GCC) |
| separador de dígitos | `1'000'000` | error |
| plantillas de variables | `template <typename T> constexpr T pi = ...;` | aviso |

## Compilar los ejemplos

```bash
cd code && ./compila.sh
```

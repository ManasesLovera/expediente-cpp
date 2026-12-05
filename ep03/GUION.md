# Expediente C++ #03 — "El renacimiento: nace el C++ moderno"

Guion v1 · español latino neutro · voz Rodrigo · objetivo 10–12 min

> Notación: **[F#]** = fuente en FUENTES.md. Texto en `TEXTO EN PANTALLA` = rótulo visual, no se narra.

---

## ESCENA 1 — Hook
`C++03 · C++11` · `EL MISMO PROGRAMA`

Dos hojas, un mismo programa. Las dos suman tres números y escriben seis. La de arriba es C++ de dos mil tres: un iterador con un tipo larguísimo, y tres llamadas a push_back. La de abajo es C++11: una lista entre llaves, y un for que dice exactamente lo que hace [F7]. Si compilas la hoja nueva como C++03, el compilador la rechaza [F7]. Entre estas dos hojas nació el C++ moderno. Hoy abrimos ese expediente.

## ESCENA 2 — Por qué C++11
`C++0x → C++11` · `ISO/IEC 14882:2011`

Primero, vamos a ver por qué C++11 cambió la forma de programar, y qué queremos decir cuando hablamos de C++ moderno.

Durante años, el nuevo estándar tuvo un nombre provisional: C++0x, porque se esperaba publicarlo antes de dos mil diez [F2][F4]. Se aprobó en agosto de dos mil once, como estándar internacional ISO [F1][F2]. Llegaba trece años después de C++98.

El propio Bjarne Stroustrup lo resumió así: sorprendentemente, C++11 se siente como un lenguaje nuevo; las piezas encajan mejor que antes [F4]. La idea de fondo no cambió: abstracciones que no cuestan más que el código escrito a mano. Lo que cambió es cuánto puedes decirle al compilador.

Eso es, en pocas palabras, el C++ moderno: escribir la intención, no la mecánica. Que el tipo diga quién es dueño de la memoria, que el compilador deduzca lo obvio, y que los errores aparezcan al compilar, no en producción. Lo vamos a ver en grupos de novedades, cada uno con su problema, su sintaxis y su error típico.

## ESCENA 3 — Escribir menos y decir más
`auto · decltype · for de rango · nullptr · enum class · { }`

Ahora vamos a hablar de escribir menos y decir más: auto, decltype, el for de rango, nullptr, enum class y la inicialización con llaves. Todas resuelven el mismo problema: código largo que repite lo que el compilador ya sabe.

Con auto, la variable toma el tipo de su inicializador. Aquí, find devuelve un iterador de un map de strings a enteros; antes había que escribir ese tipo completo, y ahora basta con auto [F2][F7]. decltype hace la pregunta al revés: te da el tipo de una expresión, sin evaluarla. Y el for de rango recorre cualquier contenedor, sin iteradores a la vista [F2].

nullptr resuelve una ambigüedad vieja. NULL es un cero disfrazado, y su definición depende de cada implementación [F12]. Si tienes una función f para enteros y otra para punteros, f con cero elige la de enteros, y f con nullptr elige la de punteros. Pero f con NULL ni siquiera compila: la llamada es ambigua [F7].

enum class crea enumeraciones con su propio ámbito. Sus nombres no chocan con los de otros enums, y no se convierten solas a entero: si quieres el número, lo pides con static_cast [F2][F7].

Y las llaves sirven para inicializar casi todo: un vector con sus valores, un map con sus pares. Además, protegen. Con el signo igual, tres punto siete se convierte en tres, sin protestar. Con llaves, es un error: conversión con estrechamiento [F11][F7]. Ese es el error común: creer que las llaves y el igual son lo mismo.

## ESCENA 4 — Lambdas
`[captura](parámetros) { cuerpo }`

Ahora vamos a ver las lambdas: funciones que escribes justo donde las necesitas. Resuelven un problema concreto: pasarle comportamiento a un algoritmo, sin crear una clase aparte.

En C++98, para ordenar de mayor a menor necesitabas una función, o un objeto función, definido lejos de donde se usaba. En C++11 lo escribes en el mismo lugar: corchetes, parámetros y cuerpo [F2]. sort recibe la lambda, y el número más grande, el nueve, queda primero [F7].

Los corchetes son la captura: dicen qué variables del entorno entran a la lambda. Aquí capturamos límite por valor, y count_if cuenta dos números mayores que cinco [F7].

El error común es olvidar la captura. Con los corchetes vacíos, la lambda no ve a límite, y el compilador lo dice sin rodeos: límite no está capturada [F7].

## ESCENA 5 — Mover en vez de copiar
`T&&` · `std::move`

Ahora vamos a hablar de mover en vez de copiar: rvalue references y move semantics, es decir, referencias a valores temporales y semántica de movimiento. Resuelven un costo escondido: copias enormes de objetos que nadie iba a volver a usar.

Una rvalue reference se escribe con dos ampersands, y se enlaza a valores que están por desaparecer [F2]. Con ella, una clase puede tener un constructor de movimiento: en lugar de duplicar los datos, se queda con ellos.

Aquí, un string de un millón de caracteres entra dos veces en un vector. La primera vez se copia completo. La segunda, std::move lo convierte en un valor que se puede mover, y el vector solo toma su memoria interna [F8][F7]. La salida lo confirma: el vector guarda un millón, y el string original, cero.

Y ahí está el error común: seguir usando el objeto después de moverlo. En GCC este string quedó vacío, pero el estándar solo promete un estado válido y no especificado [F8]. Después de std::move, asígnale un valor nuevo, o no lo toques.

## ESCENA 6 — Memoria sin delete
`unique_ptr · shared_ptr`

Ahora vamos a ver la memoria sin delete: unique_ptr y shared_ptr, los punteros inteligentes. Resuelven el problema que abrió el episodio anterior: memoria que se pide, y nunca se devuelve.

unique_ptr tiene un único dueño. Cuando sale de ámbito, borra el objeto por ti: es RAII aplicado a la memoria [F2]. Puedes transferir la propiedad con std::move. El puntero de origen queda vacío, y al final, el archivo se cierra solo [F7].

¿Y si intentas copiarlo? No compila: el constructor de copia está borrado, porque dos dueños únicos serían una contradicción [F7]. Ese mensaje, uso de una función borrada, es el error más típico con unique_ptr.

shared_ptr permite varios dueños, y lleva la cuenta. Dentro de las llaves hay dos; al salir, queda uno. Cuando la cuenta llega a cero, el objeto se libera [F7]. Y el viejo auto_ptr, que al copiarse pasaba la propiedad sin avisar, queda obsoleto en C++11. GCC ya lo dice: usa unique_ptr [F5][F7].

## ESCENA 7 — Trabajo en compilación
`constexpr · override · final · ...`

Ahora vamos a hablar de llevar más trabajo al compilador: constexpr, override y final, y las plantillas variádicas. Resuelven errores que antes aparecían al ejecutar, o que nunca aparecían.

constexpr marca funciones que pueden calcularse al compilar. Factorial de cinco se comprueba con static_assert, y factorial de cuatro fija el tamaño de un arreglo [F2][F7]. En C++11, eso sí, el cuerpo debía caber en un solo return [F10].

override protege contra un error silencioso. Aquí, Círculo quiere redefinir área, pero olvidó el const. Sin override, sería otra función distinta, y nadie se enteraría. Con override, el compilador avisa: está marcada override, pero no redefine nada [F7]. Y final impide que alguien herede de Círculo [F2].

Las plantillas variádicas aceptan cualquier número de argumentos, de cualquier tipo. Imprime toma el primero, lo escribe, y se llama con el resto, hasta que no queda nada [F2][F7].

## ESCENA 8 — La biblioteca nueva
`array · unordered_map · thread · mutex · future`

Ahora vamos a ver la biblioteca nueva de C++11: std::array, unordered_map, y las herramientas de concurrencia: thread, mutex y future. Resuelven algo que C++98 no tenía: tablas hash estándar, y una forma estándar de usar varios hilos.

std::array es un arreglo de tamaño fijo que conoce su tamaño. unordered_map es una tabla hash: busca por clave, sin mantener un orden [F2][F7].

Con thread, lanzar un hilo ya es parte de la biblioteca estándar [F2]. Dos hilos suman cien mil cada uno sobre el mismo total. El mutex, con lock_guard, garantiza que solo uno toque el total a la vez, y el resultado es exacto: doscientos mil. Y future recoge el valor de una tarea asíncrona: cuarenta y dos [F7].

El error común con hilos es olvidar join. Si un thread se destruye mientras sigue unido a un hilo, el programa llama a terminate, y aborta [F9][F7].

## ESCENA 9 — C++14
`C++14 · 2014`

Ahora vamos a hablar de C++14, el estándar que llegó tres años después. No es una revolución: completa y pule lo que empezó C++11.

Las lambdas se vuelven genéricas: con auto en los parámetros, mayor sirve para enteros o decimales. Y las funciones deducen su tipo de retorno: doble devuelve int, sin decirlo [F3][F7].

Llega make_unique, la pareja que le faltaba a make_shared, para no escribir new [F6]. constexpr se vuelve más flexible, y admite bucles. Aparecen los literales binarios, el separador de dígitos con comilla simple, y las plantillas de variables, como pi de float [F3][F7].

Compilado como C++14, todo funciona. Compilado como C++11, el mismo archivo falla: el retorno deducido, el bucle en constexpr, auto en la lambda, make_unique y el separador de dígitos son errores. Los literales binarios y las plantillas de variables dan avisos [F7].

## ESCENA 10 — Antes y después
`ANTES · DESPUÉS` · `PRÓXIMO: C++17`

Para cerrar, vamos a comparar el antes y el después: cómo se veía C++03, y cómo se ve el C++ moderno.

Antes, el tipo del iterador ocupaba media línea, NULL era un cero, y cada new necesitaba su delete. Después, el compilador deduce, nullptr es un puntero, y la memoria tiene dueño. El lenguaje es el mismo; lo que cambió es cuánto trabajo hace el compilador por ti.

En el próximo expediente: C++17, el siguiente estándar. Nos vemos ahí.

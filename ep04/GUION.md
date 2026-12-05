# Expediente C++ #04 — "C++17: menos ceremonia"

Guion v1 · español latino neutro · voz Chatterbox (por defecto) · objetivo 8–9 min

> Notación: **[F#]** = fuente en FUENTES.md. Texto en `TEXTO EN PANTALLA` = rótulo visual, no se narra.
> Público: cualquier persona, sin experiencia previa. Cada término se explica la primera vez que aparece.

---

## ESCENA 1 — Hook
`C++14 · C++17` · `EL MISMO PROGRAMA`

Este programa busca peras en un inventario, y después imprime todo lo que hay. Arriba está escrito en C++14: fíjate cuántas palabras gasta solo en nombrar tipos. Abajo está el mismo programa en C++17. Hace exactamente lo mismo, y la salida es idéntica [F7]. Lo que desapareció es la ceremonia: palabras que el compilador ya sabía. C++17 se publicó en diciembre de 2017 [F1], y este es su expediente.

## ESCENA 2 — Desempaquetar y decidir
`structured bindings · if con inicializador · if constexpr`

Empecemos por tres herramientas para desempaquetar datos y tomar decisiones: los structured bindings, el if con inicializador y el if constexpr. Las tres resuelven lo mismo: código que da vueltas para decir algo simple.

Primero, un poco de contexto. En C++, una función devuelve una sola cosa. Si quieres devolver dos, por ejemplo un nombre y un puntaje, los guardas en un pair: una cajita con dos compartimentos. El problema es sacarlos, porque los compartimentos se llaman first y second, y esos nombres no dicen nada. Con los structured bindings abres la caja y le pones nombre a cada pieza, en una sola línea: auto, y entre corchetes, name y score [F3][F7]. El error común: tienes que poner tantos nombres como piezas tiene la caja. Si pides tres nombres para una caja de dos, el programa no compila [F7].

Ahora, el if con inicializador. Muchas veces creas una variable solo para revisarla en un if. Por ejemplo, buscas una manzana en el inventario, y guardas el resultado en it, que es como un dedo que apunta a lo que encontraste. En C++17 puedes crear esa variable dentro del mismo if, antes de un punto y coma [F2][F7]. La ventaja es que la variable vive solo dentro del if. Si intentas usarla después, el compilador te dice que no existe [F7]. Así no quedan variables sueltas en el resto del programa.

Y el if constexpr. Para entenderlo hay que saber qué es una plantilla, o template: una receta de función que el compilador cocina para cada tipo de dato que le pases. Esta receta, describe, recibe un número o un texto. Con un if normal, el compilador cocina las dos ramas para cada tipo, aunque una nunca se ejecute. Y con un texto, la rama de los números no tiene sentido: el programa no compila [F7]. Con if constexpr, la decisión se toma al compilar, y la rama que no sirve se descarta [F2][F7].

## ESCENA 3 — Plantillas más cortas
`fold expressions · CTAD`

Ahora vamos a ver cómo C++17 acorta las plantillas, con dos ideas: las fold expressions, o expresiones de plegado, y CTAD: Class Template Argument Deduction, la deducción de los argumentos de una plantilla de clase. Las dos ahorran trabajo repetitivo.

Imagina una función sum que acepta cualquier cantidad de números: dos, cuatro o diez. En C++14 había que escribirla con un truco: una versión suma el primer número y se llama a sí misma con el resto, hasta quedarse sin números [F7]. Funciona, pero hay que leerla dos veces para entenderla. En C++17 cabe en una línea: values, más, y tres puntos. Eso es una fold expression: toma la lista y la pliega con el signo más, como un papel doblado en acordeón [F5]. El resultado es el mismo: diez [F7].

CTAD quita otra repetición. Un pair o un vector son plantillas de clase: cajas que pueden guardar cualquier tipo de dato, pero antes tenías que decir cuál, entre los signos de menor y mayor. Desde C++17, el compilador lo deduce de los valores que pones dentro [F6][F7]. Un pair con siete y dos punto cinco ya sabe que guarda un entero y un decimal. El error común: un vector con Ana y Luis entre comillas no es un vector de strings. Para C++, un texto entre comillas es un puntero a letras, y eso es lo que deduce. Por eso, pedirle el tamaño al primer nombre no compila [F7]. Cuando el tipo importa, escríbelo.

## ESCENA 4 — Menos repetición al declarar
`inline · namespace a::b::c · [[nodiscard]] · copy elision`

Vamos ahora con cuatro cambios que quitan repetición al declarar: las variables inline, los namespaces anidados, atributos como nodiscard, y la copy elision garantizada. Algunos nombres suenan técnicos, pero la idea de cada uno es sencilla.

Los programas grandes se reparten en muchos archivos. Lo que comparten va en un archivo de cabecera, un header, que se copia dentro de cada archivo que lo incluye. Si en el header defines una variable, como max_users, cada archivo recibe su propia copia, y al juntarlos, el enlazador protesta: definición múltiple [F7]. Con la palabra inline, C++17 te deja definirla en el header, y todos comparten la misma variable [F2][F7].

Los namespaces son como apellidos para los nombres, para que dos librerías no choquen. Antes, un apellido de tres niveles se escribía con tres pares de llaves. Ahora basta con una línea: shop, cart y tax, separados por dos puntos dobles [F2][F7].

Los atributos son notas para el compilador, entre doble corchete. nodiscard significa: no ignores lo que te devuelvo [F8]. Si la función save responde verdadero o falso para avisar si pudo guardar, y alguien la llama sin mirar la respuesta, el compilador le da un aviso [F7]. C++17 trae también maybe_unused, para decir: sé que no uso esto, y fallthrough, para los switch [F2].

Y la copy elision garantizada. Cuando una función devuelve un objeto, antes se fabricaba adentro, y luego se copiaba o se movía afuera. Los compiladores solían saltarse ese paso, pero no estaba garantizado. Este Ticket no se puede copiar ni mover: en C++14, devolverlo desde una función es un error [F7]. En C++17, el objeto se construye directamente en su destino final, así que compila y funciona [F9][F7].

## ESCENA 5 — Tipos de vocabulario
`optional · variant · any · string_view`

Ahora vamos a ver los tipos de vocabulario: optional, variant, any y string_view. Se llaman así porque le dan palabras al código para decir cosas comunes: puede que no haya nada, es una cosa u otra, es cualquier cosa, y solo estoy mirando este texto.

optional guarda un valor que puede estar, o no estar [F10]. Antes, para decir no lo encontré, se usaban trucos: devolver cero, o menos uno, y esperar que todos recordaran el acuerdo. Con optional, find_age devuelve la edad de Ana, o nullopt, que significa nada [F7]. Y value_or te deja elegir un valor de reserva para cuando no hay nada.

variant guarda una sola cosa, de una lista cerrada de tipos, y siempre sabe cuál tiene [F11]. Esta celda puede tener un entero o un texto. Si le pides el tipo equivocado, no te devuelve basura: lanza un error que puedes atrapar [F7]. any va más lejos: guarda un valor de casi cualquier tipo [F12]. Es flexible, pero para sacarlo tienes que saber el tipo exacto, así que conviene usarlo poco.

Y string_view: una ventana para mirar un texto sin copiarlo. Una función como count_spaces puede recibir un string o un texto entre comillas, y ninguno se copia [F13][F7]. Pero una ventana no es dueña de lo que mira. Ser dueño significa ser el responsable de guardar ese texto en memoria, y de liberarlo al final. Aquí está el error común: make_greeting devuelve un string temporal, que se destruye al terminar la línea. La ventana se queda mirando memoria que ya se liberó. Compila sin avisos, pero el sanitizer de direcciones lo atrapa: uso de memoria después de liberarla [F7]. La regla es simple: el texto debe vivir más que la ventana [F13].

## ESCENA 6 — La biblioteca: archivos y trabajo en paralelo
`std::filesystem · std::execution::par`

Ahora vamos a ver dos regalos de la biblioteca estándar: filesystem, para trabajar con archivos y carpetas, y los algoritmos paralelos, para repartir trabajo entre los núcleos del procesador.

Antes, para crear una carpeta o listar archivos, cada sistema operativo tenía su propia forma, o había que usar una librería externa. filesystem nació en la librería Boost, pasó por una especificación técnica de ISO, y en C++17 entró al estándar [F14]. Este programa crea la carpeta report, escribe un archivo, y lo lista con su tamaño: notes.txt, cinco bytes [F7].

Los algoritmos paralelos reciben un primer argumento nuevo: la política de ejecución. Con par, le das permiso a sort para repartir el trabajo en varios hilos, que son como varios trabajadores a la vez [F15]. Pero es un permiso, no una orden. En esta máquina, GCC sin la librería TBB compila y ordena bien, pero usa un solo hilo [F16][F7]. Antes de suponer que algo va más rápido, mídelo.

## ESCENA 7 — Lo que se eliminó
`ELIMINADO · OBSOLETO`

Ahora vamos a ver qué se eliminó en C++17, y qué quedó obsoleto: es decir, que todavía existe, pero ya no se recomienda.

C++17 limpió la casa. Quitó auto_ptr, el puntero inteligente que ya había reemplazado unique_ptr. Quitó la palabra register, los trígrafos, random_shuffle, y las viejas especificaciones de excepciones dinámicas [F2]. Y quitó algo curioso: sumarle uno a un bool, un valor que solo puede ser verdadero o falso. En C++14 era solo un aviso. En C++17 es un error [F7].

Ojo: que el estándar quite algo no significa que tu compilador lo rechace al instante. GCC todavía acepta register y auto_ptr, pero con un aviso [F7]. Trata esos avisos como errores. Y entre lo obsoleto quedaron std::iterator, result_of y la cabecera codecvt [F2].

## ESCENA 8 — Cierre
`ANTES · DESPUÉS` · `PRÓXIMO: C++20`

Para cerrar, volvamos a las dos hojas del principio.

La de C++14 nombraba cada tipo y cada paso. La de C++17 dice lo mismo con menos palabras: desempaqueta con nombres claros, crea las variables justo donde se usan, y deja que el compilador deduzca lo obvio [F7]. Eso es menos ceremonia: no se trata de escribir menos por escribir menos, sino de que lo importante se vea.

En el próximo expediente llega C++20, con cuatro grandes novedades: conceptos, rangos, módulos y corrutinas [F17]. Te espero ahí.

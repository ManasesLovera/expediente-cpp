# Expediente C++ #02 — "Las piezas del lenguaje"

Guion v1 · español latino neutro · voz Rodrigo · objetivo 10–12 min

> Notación: **[F#]** = fuente en FUENTES.md. Texto en `TEXTO EN PANTALLA` = rótulo visual, no se narra.

---

## ESCENA 1 — Hook
`COMPILA SIN AVISOS` · `4000 BYTES PERDIDOS`

Este programa compila sin un solo aviso. Se ejecuta, imprime cuarenta y dos y termina con éxito. Y aun así, tiene un error: pidió memoria y nunca la devolvió [F7]. En C++, cada pieza del lenguaje existe porque alguien tropezó con un problema como este. Hoy abrimos la caja de piezas.

## ESCENA 2 — Anatomía de un programa
`main` · `PREPROCESADOR → COMPILADOR → ENLAZADOR`

Empecemos por lo más básico: la anatomía de un programa. Vamos a ver dónde empieza, qué es main, y qué pasa entre el código que escribes y el ejecutable que corres.

Todo programa de C++ empieza en una función llamada main. Si main llega al final sin un return, es como si devolviera cero: todo salió bien [F3].

El programa más pequeño que vale la pena cabe en una ficha. Incluye iostream, envía un saludo a std::cout, la salida estándar, y devuelve cero. Lo compilamos con g++, en modo C++98, con todas las advertencias activadas. Así compilamos cada ejemplo de este episodio [F7].

Pero el texto que escribes no se ejecuta tal cual. Primero, el preprocesador resuelve las líneas con numeral, como include, que pega el contenido de otros archivos. Luego, el compilador traduce cada archivo por separado a código objeto. Al final, el enlazador une todas esas piezas en un ejecutable [F8].

Esa separación tiene una consecuencia. Aquí declaramos una función doble, pero nunca la definimos. El compilador confía en la promesa y no se queja. Quien protesta es el enlazador: referencia indefinida a doble [F7]. Cuando veas ese mensaje, no busques un error de sintaxis: falta una definición.

## ESCENA 3 — Tipos, operadores y funciones
`int · double · bool · char` · `SOBRECARGA`

Ahora vamos a hablar de tipos, operadores y funciones: las piezas con las que se escribe cada línea. Veremos qué problema resuelve tener tipos, y qué es la sobrecarga.

C++ es un lenguaje con tipos estáticos. Cada variable tiene un tipo que el compilador conoce antes de ejecutar nada: int para enteros, double para decimales, bool para verdadero o falso. Por eso el compilador elige la operación correcta, y por eso puede sorprenderte.

Mira esta línea. Siete entre dos se guarda en un double, pero el resultado es tres. Los dos operandos son enteros, así que la división es entera, y el decimal se pierde antes de llegar a la variable. Si uno de los operandos es decimal, el resultado es tres punto cinco [F7]. El control de flujo, en cambio, se heredó casi intacto de C: if, for, while y switch. En el mismo ejemplo, un for cuenta de cero a dos, y un if con el operador módulo deja pasar solo los pares: cero y dos [F7].

Las funciones agrupan trabajo con un nombre. Y C++ permite algo que C no permitía: la sobrecarga. Dos funciones pueden llamarse igual si reciben parámetros distintos. Área con un radio calcula un círculo; área con base y altura, un rectángulo. El compilador elige según los argumentos.

El error típico es la ambigüedad. Si existen imprime con long e imprime con double, y llamas imprime con un cinco, que es int, ninguna opción gana. El compilador se niega: la llamada es ambigua [F7].

## ESCENA 4 — Memoria: punteros, referencias y const
`PUNTERO = DIRECCIÓN` · `REFERENCIA = OTRO NOMBRE` · `new / delete`

Llegamos a la memoria. Vamos a ver qué son los arrays, los punteros y las referencias, para qué sirve const, y cómo se pide y se devuelve memoria con new y delete.

Aquí está el corazón de C++: el control directo de la memoria. Un array es una fila de elementos del mismo tipo, uno junto a otro. Un puntero guarda una dirección: con el asterisco llegas al valor que vive ahí.

C++ añadió las referencias: un segundo nombre para una variable que ya existe. Si una función recibe una referencia, trabaja con el original, no con una copia. Así, suma uno puede cambiar la x de main.

Para proteger lo que no debe cambiar existe const. Si declaras un límite constante e intentas reasignarlo, el compilador lo detiene: asignación de una variable de solo lectura [F7]. Es una promesa que el compilador hace cumplir.

Y cuando no sabes cuánta memoria vas a necesitar, la pides en tiempo de ejecución con new, y la devuelves con delete. La regla es estricta: lo que pides con new, entre corchetes, se libera con delete, también con corchetes. Mezclarlos es comportamiento indefinido [F9]. GCC lo avisa con una advertencia, pero el programa compila igual [F7]. Y si olvidas el delete, tienes la fuga del principio.

## ESCENA 5 — Clases
`CONSTRUCTOR · DESTRUCTOR` · `HERENCIA · virtual`

Ahora vamos a hablar de las clases: constructores, destructores, herencia y funciones virtuales. Son la pieza que dio origen a C++, y veremos qué problema resuelve cada una.

Las clases son la razón por la que C++ nació: juntan los datos con las funciones que los manejan, y deciden qué es público y qué es privado.

Un constructor prepara el objeto cuando nace: aquí, el cuadrado recibe la medida de su lado. Un destructor se ejecuta cuando el objeto muere, de forma automática. Los destructores estuvieron entre las primeras piezas de C with Classes, en mil novecientos ochenta [F2].

Con la herencia, una clase derivada reutiliza y especializa a otra. Un cuadrado es una figura. Y con las funciones virtuales llega el polimorfismo: a través de un puntero a figura, el programa llama al área del cuadrado real y obtiene nueve.

El error común es olvidar virtual. Sin esa palabra, la llamada se decide por el tipo del puntero, no por el objeto. Esta referencia apunta a un cuadrado, y aun así imprime cero [F7]. Y una regla más: si vas a borrar objetos derivados a través de la base, el destructor de la base también debe ser virtual [F10].

## ESCENA 6 — Namespaces, excepciones y templates
`std::` · `try / catch` · `template <typename T>`

Siguiente tema: tres herramientas para programas grandes. Vamos a ver los namespaces, las excepciones y los templates, y qué problema resuelve cada uno.

Los programas grandes mezclan código de muchos autores, y los nombres chocan. Los namespaces ponen apellido a los nombres. Toda la biblioteca estándar vive en std. Si escribes cout a secas, el compilador no lo encuentra, y hasta te sugiere el nombre completo: std::cout [F7].

Las excepciones separan el camino normal del camino de error. La función lanza con throw, y quien la llamó atrapa con try y catch, aunque esté varios niveles más arriba. Dividir entre cero ya no devuelve un valor raro: avisa con un mensaje claro.

Y los templates resuelven otro problema: escribir la misma función una vez por tipo. Mayor, con T, sirve para enteros, decimales y cadenas. El compilador genera cada versión cuando la necesita [F1].

Pero la deducción es estricta. Si llamas a mayor con un tres y un dos punto cinco, el compilador deduce dos tipos distintos para T, int y double, y no elige por ti: no hay función que coincida [F7].

## ESCENA 7 — STL: contenedores, iteradores y algoritmos
`ALEX STEPANOV` · `SAN DIEGO · 1994`

Ahora vamos a hablar de la STL, la biblioteca estándar de plantillas. Veremos sus tres piezas, contenedores, iteradores y algoritmos, y por qué cambiaron la forma de programar en C++.

Con templates se construyó la pieza más influyente de esta época: la STL. La diseñó Alex Stepanov, y el comité la aceptó en mil novecientos noventa y cuatro, en San Diego [F2].

Su idea es separar tres cosas. Los contenedores guardan datos, como vector. Los algoritmos trabajan sobre ellos, como sort. Y los iteradores hacen de puente: marcan el principio y el final de un rango. Por eso un mismo sort sirve para muchos contenedores. Además de vector, la biblioteca trae list, deque, set y map, y decenas de algoritmos, como find, copy o count [F1].

Aquí el vector recibe cuarenta y dos, siete y diecinueve, sort los ordena, y un iterador los recorre: siete, diecinueve, cuarenta y dos [F7]. Funciona, pero fíjate en el tipo del iterador. Es largo. Recuérdalo: volverá.

## ESCENA 8 — RAII
`RESOURCE ACQUISITION IS INITIALIZATION`

Ahora vamos a ver qué es RAII en C++: Resource Acquisition Is Initialization. Veremos qué problema resuelve, y por qué es la base del C++ moderno.

Ahora juntemos piezas: constructores, destructores y excepciones. El problema es viejo. Abres un archivo, algo falla a mitad de camino, y la línea que lo cerraba nunca se ejecuta.

La respuesta de C++ tiene un nombre poco elegante, como admite el propio Stroustrup: RAII, la adquisición de un recurso es su inicialización [F2]. El constructor adquiere el recurso, y el destructor lo libera. Como el destructor se ejecuta siempre que el objeto sale de su ámbito, incluso si hay una excepción, el recurso no se pierde [F4].

Esta clase Archivo abre en el constructor y cierra en el destructor. Main no llama a ninguna función para cerrar, y aun así, al terminar, el programa imprime cerrado [F7]. Esta técnica es la base del C++ moderno.

## ESCENA 9 — C++98 y C++03
`ISO/IEC 14882:1998` · `ISO/IEC 14882:2003`

Con todas las piezas sobre la mesa, toca ver cómo se volvieron oficiales. Vamos a hablar de C++98, el primer estándar ISO del lenguaje, y de C++03, su corrección.

Todas estas piezas necesitaban un acta oficial. El comité de ANSI se formó en mil novecientos noventa y el de ISO en mil novecientos noventa y uno [F1]. Tras años de votaciones, el estándar ISO de C++ se ratificó en mil novecientos noventa y ocho: C++98 [F2]. Ese mismo año salió la tercera edición de The C++ Programming Language, y al siguiente, miembros del comité fundaron Boost, para preparar bibliotecas candidatas al estándar [F1].

C++98 fijó el lenguaje y su biblioteca: namespaces, excepciones, templates, el tipo bool, los nuevos operadores de conversión y la identificación de tipos en tiempo de ejecución. En la biblioteca entraron string, los flujos de entrada y salida, y los contenedores, iteradores y algoritmos de la STL [F1].

Cinco años después llegó C++03. No fue una versión con grandes novedades, sino una corrección técnica: arregló noventa y dos defectos del núcleo y ciento veinticinco de la biblioteca [F1]. Su aporte más visible fue definir la inicialización por valor [F6]. Para quien programaba, C++98 y C++03 eran prácticamente el mismo lenguaje.

## ESCENA 10 — Cierre
`DOLORES DE C++98` · `PRÓXIMO: C++11`

Para cerrar, revisemos lo que todavía dolía. Vamos a ver qué problemas dejó abiertos C++98, y por qué prepararon el terreno para C++11.

Con C++98 en la mano, los programadores trabajaron durante años. Y también acumularon quejas.

Los tipos de los iteradores eran larguísimos. Escribir dos mayores que seguidos, al cerrar un template dentro de otro, era un error de compilación [F7]. El único puntero inteligente estándar, auto_ptr, acabaría declarado obsoleto en C++11 y eliminado en C++17 [F5]. Y la memoria seguía dependiendo de no olvidar un delete. Tampoco había hilos en la biblioteca estándar: llegarían en C++11 [F11].

Esos dolores son el siguiente capítulo. En el próximo expediente: C++11, el renacimiento. El momento en que nace el C++ moderno.

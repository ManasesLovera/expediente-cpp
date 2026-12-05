# Expediente C++ #01 — "El problema que lo creó"
Guion v1 · español latino neutro · objetivo 5–7 min

> Notación: **[F#]** = fuente en FUENTES.md. Texto en `TEXTO EN PANTALLA` = rótulo visual, no se narra.

---

## ESCENA 1 — Hook (0–15 s)
`VELOCIDAD  vs  ORGANIZACIÓN`

Imagina que tienes que elegir. Un lenguaje que te deja organizar las ideas con claridad, pero que es lento. U otro que vuela, pero que te obliga a escribir código difícil de mantener. En 1979, un joven investigador se negó a elegir. Este es el expediente de C++.

## ESCENA 2 — El mundo antes
`BELL LABS · 1969–1973` · `SIMULA 67`

Para entender C++, primero hay que abrir dos carpetas. La primera es C. Lo creó Dennis Ritchie en los Laboratorios Bell, a partir del lenguaje B de Ken Thompson, entre 1971 y 1973 [F6]. En el verano de 1973, el núcleo de UNIX se reescribió en C [F6]. C era rápido, cercano a la máquina y portable.

La segunda carpeta es Simula 67. Simula introdujo algo que C no tenía: las clases. Con ellas podías modelar un sistema como un conjunto de objetos con su propio comportamiento. De Simula, C++ heredaría las clases, las clases derivadas y las funciones virtuales [F2].

Dos herramientas brillantes, cada una con un lado débil.

## ESCENA 3 — Quién es Bjarne Stroustrup
`FICHA: STROUSTRUP, BJARNE` · `AARHUS 1950` · `CAMBRIDGE, PH.D. 1979`

Bjarne Stroustrup nació en Aarhus, Dinamarca, en 1950. Estudió matemáticas y ciencias de la computación en la Universidad de Aarhus, y en 1979 obtuvo su doctorado en Ciencias de la Computación en la Universidad de Cambridge, en Inglaterra [F1].

Durante el doctorado escribió un simulador de sistemas distribuidos en Simula. El lenguaje le encantó: el código estaba bien organizado y el compilador detectaba errores de tipo. Pero la implementación era otra historia. Los tiempos de enlace eran malos, y más del ochenta por ciento del tiempo de ejecución se iba en el recolector de basura [F3].

Para terminar su trabajo, reescribió el simulador en BCPL. Esta vez el programa corrió lo bastante rápido, pero escribirlo y depurarlo fue, en sus palabras, horrible [F3].

Ese mismo año, 1979, se mudó a Nueva Jersey para unirse al Centro de Investigación en Ciencias de la Computación de los Laboratorios Bell [F1].

## ESCENA 4 — El problema
`MURRAY HILL · ABRIL 1979` · `UNIX + RED`

En Bell Labs le tocó un problema concreto: analizar cómo distribuir el núcleo de UNIX a través de una red, y cómo dividirlo en módulos [F3].

Y ahí volvió el dilema. Quería la organización de Simula, con clases y verificación estricta de tipos. Pero también quería la velocidad de BCPL, una conexión sencilla con otros lenguajes y facilidad para llevar el programa a otras máquinas [F3].

Ninguna herramienta de su época le daba todo eso junto. Así que decidió construirla.

## ESCENA 5 — De "C with Classes" a C++
`ABRIL 1979: C WITH CLASSES` · `OCT 1979: Cpre` · `1983: C++` · `OCT 1985: CFRONT 1.0`

En abril de 1979 empezó a trabajar en lo que llamó "C with Classes", C con clases [F2][F3]. No partió de cero: tomó C y le añadió ideas de Simula. Para octubre de 1979 ya tenía un preprocesador, llamado Cpre, que agregaba clases al estilo Simula al lenguaje C [F3].

Él mismo lo resumió así: quería escribir programas de sistemas eficientes, en los estilos que fomentaba Simula 67 [F2].

El lenguaje creció. Durante un tiempo se pensó en llamarlo C84, pero en el verano de 1983 Rick Mascitti propuso otro nombre: C++ [F2][F3]. En C, el operador "más más" incrementa una variable en uno. C++ era, literalmente, el siguiente paso de C.

Para compilarlo nació Cfront. Lo curioso es que Cfront estaba escrito en el propio C++, y para arrancarlo se usó un traductor de "C with Classes" a C [F2]. En agosto de 1983, C++ ya se usaba dentro de AT&T, y en octubre de 1985 salió la primera implementación comercial [F2][F4], junto con el libro "The C++ Programming Language" [F3].

## ESCENA 6 — Por qué se adoptó
`COMPATIBILIDAD` · `RENDIMIENTO` · `ABSTRACCIÓN`

¿Por qué funcionó? Primero, por la compatibilidad con C. Stroustrup eligió C por su flexibilidad, su eficiencia, su disponibilidad y su portabilidad [F3]. Para él, ser compatible con C fue una decisión clave de diseño, no un truco de marketing [F7]. Los programadores podían reutilizar su código y sus herramientas.

Segundo, el rendimiento. Su regla era que una característica no solo debía ser útil: también debía ser asequible en costo [F7].

Y tercero, las abstracciones. Mira esta pila en C. Los datos están a la vista y cualquiera puede romperlos. Ahora mira la misma pila en C++. La clase protege sus datos, y si alguien intenta tocarlos desde afuera, el compilador lo detiene. Mismo rendimiento, mejor organización.

## ESCENA 7 — Dónde se usa hoy
`EXPEDIENTE: APLICACIONES` · `fuente: stroustrup.com/applications.html`

¿Y hoy? Stroustrup mantiene una lista pública de aplicaciones escritas en C++, con la advertencia de que no garantiza que todas estén al día [F5]. En ella aparecen las principales aplicaciones de Adobe, como Photoshop e Illustrator; el navegador Chromium de Google; Firefox de Mozilla; el servidor de bases de datos MySQL; y el sistema de conducción autónoma de un rover de la NASA en Marte, desarrollado en JPL [F5].

Según isocpp.org, los usuarios de C++ se cuentan por millones, y su comité de estandarización reúne a unas doscientas personas [F4].

## ESCENA 8 — Cierre y gancho
`CASO ABIERTO` · `PRÓXIMO EXPEDIENTE: C++98`

El dilema de 1979 no se resolvió eligiendo un bando. Se resolvió con un lenguaje que intentó darte las dos cosas: velocidad y organización.

Pero un lenguaje que usan millones de personas necesita reglas comunes. En 1998 llegó el primer estándar ISO: C++98 [F7].

En el próximo expediente abrimos esa carpeta: los fundamentos del lenguaje, C++98 y C++03. Nos vemos ahí.

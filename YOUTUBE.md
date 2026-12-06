# Expediente C++ — Títulos y descripciones para YouTube

Títulos, descripciones, capítulos y textos de miniatura para los 8 episodios de la
playlist **"Expediente C++ | Curso en español: de 1979 a C++ moderno"**:
<https://www.youtube.com/playlist?list=PLDec35dxaOGE>.

Basado en `prompts/ep01`–`ep08` y en los guiones de ep01–ep04 (actualizado el 2026-12-06).

## Criterios usados

- **Título de 45-65 caracteres**, con la palabra clave ("C++", la versión o la
  herramienta) en las primeras palabras: YouTube corta el título en móvil y en
  las sugerencias.
- **Brecha de curiosidad sin mentir**: cada título promete algo que el video
  realmente entrega (una pregunta, un antes/después, un error que compila). El
  clickbait que no cumple hunde la retención y el algoritmo lo castiga.
- **Marca de serie al final** (`| Expediente C++ #0N`) para que se reconozca en
  sugeridos sin gastar el inicio del título.
- **Las dos primeras líneas de la descripción** (~150 caracteres) son las que se
  ven sin pulsar "más": repiten el gancho y la palabra clave.
- **Capítulos** con marca de tiempo, empezando en `0:00` (mínimo 3, de 10 s o
  más): mejoran retención y aparecen en Google. Los de ep01–ep04 salen de
  `video/timing.json` (inicio de cada escena); en ep05-ep08 hay que rellenarlos
  tras el render.
- **Una pregunta para comentarios** y un llamado a suscribirse concreto (el
  siguiente expediente), no genérico.
- **3 hashtags** como máximo: YouTube muestra los tres primeros sobre el título.
- **Sin emojis**, coherente con la regla de estilo del proyecto.
- **2 títulos alternativos** por episodio para la prueba A/B de YouTube Studio
  ("Probar y comparar"). La miniatura lleva 2-4 palabras que **complementan**
  el título, no lo repiten.
- Los datos de las descripciones de ep01–ep04 salen de sus guiones
  (verificados en sus `FUENTES.md`). En ep05-ep08 los textos describen el plan del prompt:
  revisar contra el guion final antes de publicar y borrar lo que no entre.

## Etiquetas comunes

```text
c++, cpp, curso c++, c++ en español, aprender c++, programación, c++ moderno,
bjarne stroustrup, historia de la programación, c++11, c++17, c++20, c++23,
c++26, tutorial c++, expediente c++
```

## Descripción de la playlist

```text
¿Por qué un lenguaje de 1979 sigue moviendo navegadores, motores de juegos y
software de Adobe? Abrimos el expediente de C++: quién lo creó, qué problema
quería resolver y por qué se adoptó tanto. Recorremos sus versiones hasta C++
moderno (C++11, C++17, C++20, C++23 y C++26), con sintaxis y ejemplos
compilados, Makefile y CMake, #include frente a import, y los frameworks y
librerías más usados. Curso en español, estilo editorial y collage. Empieza por
el episodio 1.
```

## Episodio 1: El problema que lo creó

- **Estado:** publicado / listo (`ep01/Expediente_CPP_01_El_problema_que_lo_creo.mp4`, 6:45).
- **Título:** `¿Por qué existe C++? El dilema que lo creó en 1979 | Expediente C++ #01`
- **Alternativa A:** `Velocidad o claridad: el problema que dio origen a C++ | Expediente C++ #01`
- **Alternativa B:** `Cómo nació C++ (y por qué sigue en Photoshop y Chrome) | Expediente C++ #01`
- **Texto de miniatura:** `VELOCIDAD vs ORGANIZACIÓN`

```text
En 1979, un joven investigador se negó a elegir entre un lenguaje organizado y
uno rápido. Así nació C++. Abrimos su expediente.

Antes de C++ había que escoger: Simula te dejaba organizar el código con clases,
pero era lento; BCPL era rápido, pero escribirlo y depurarlo era, en palabras de
Bjarne Stroustrup, "horrible". En este episodio vemos cómo ese dilema en Bell
Labs dio origen a "C with Classes", quién propuso el nombre C++, qué era Cfront
y por qué el lenguaje conquistó a la industria: compatibilidad con C,
rendimiento y abstracciones sin costo extra.

Capítulos
0:00 El dilema: velocidad vs organización
0:22 El mundo antes: C y Simula 67
1:12 Quién es Bjarne Stroustrup
2:24 El problema en Bell Labs
2:59 De "C with Classes" a C++ y Cfront
4:25 Por qué se adoptó
5:24 Dónde se usa hoy
6:08 Caso abierto: hacia C++98

Todas las fechas y citas están verificadas en fuentes primarias (stroustrup.com,
isocpp.org). Fuentes completas: [enlace a FUENTES.md / repo]

Pregunta para ti: ¿con qué lenguaje empezaste a programar? Te leo en los
comentarios.

Próximo expediente: las piezas del lenguaje y C++98. Suscríbete y activa la
campana para no perderte el caso.

Playlist completa: https://www.youtube.com/playlist?list=PLDec35dxaOGE

#cpp #programacion #historiadelaprogramacion
```

## Episodio 2: Las piezas del lenguaje

- **Estado:** listo (`ep02/ep02.mp4`, 12:37).
- **Título:** `Este código C++ compila sin avisos… y tiene un error | Expediente C++ #02`
- **Alternativa A:** `Fundamentos de C++ en 12 minutos: de main a RAII | Expediente C++ #02`
- **Alternativa B:** `Punteros, clases, STL y RAII: las piezas de C++98 | Expediente C++ #02`
- **Texto de miniatura:** `COMPILA. Y FALLA.`

```text
Un programa que compila sin un solo aviso, imprime 42 y termina con éxito… y
aun así tiene un error. Cada pieza de C++ existe por un problema así.

Fundamentos de C++ de principio a fin, explicados desde el problema que resuelve
cada pieza: main, compilación y enlace; tipos, funciones y sobrecarga; punteros,
referencias, const y memoria dinámica con new y delete; clases, herencia y
funciones virtuales; namespaces, excepciones y templates; la STL; y RAII, la
idea que evita fugas de memoria. Cerramos con C++98, el primer estándar ISO, y
C++03, su corrección.

Capítulos
0:00 Compila sin avisos y aun así falla
0:22 Anatomía de un programa: main, compilar y enlazar
1:48 Tipos, operadores y funciones
3:30 Memoria: punteros, referencias y const
4:56 Clases, herencia y polimorfismo
6:17 Namespaces, excepciones y templates
7:33 STL: contenedores, iteradores y algoritmos
8:45 RAII: adiós a las fugas de memoria
9:56 C++98 y C++03
11:33 Lo que todavía dolía (y por qué llegó C++11)

Todo el código del video está compilado. Código y cheat sheet: [enlace al repo]

Pregunta para ti: ¿qué te costó más entender al aprender C++: punteros,
templates o la STL? Cuéntamelo abajo.

Próximo expediente: C++11, el renacimiento. El momento en que nace el C++
moderno. Suscríbete para verlo.

Playlist completa: https://www.youtube.com/playlist?list=PLDec35dxaOGE

#cpp #aprenderprogramacion #cplusplus
```

## Episodio 3: El renacimiento, nace el C++ moderno

- **Estado:** listo (`ep03/ep03.mp4`, 11:00, voz Rodrigo).
- **Título:** `C++11 cambió todo: el mismo código antes y después | Expediente C++ #03`
- **Alternativa A:** `Qué es el C++ moderno (y por qué empezó en C++11) | Expediente C++ #03`
- **Alternativa B:** `auto, lambdas, move y smart pointers: nace C++ moderno | Expediente C++ #03`
- **Texto de miniatura:** `C++03 → C++11`

```text
El mismo programa en C++03 y en C++11, lado a lado. La diferencia se ve antes de
explicarla: así nació el C++ moderno.

C++11 cambió la forma de escribir C++. Vemos qué significa "moderno" y cada
novedad desde el problema que resuelve, con su error típico compilado: auto,
decltype, for de rango, nullptr, enum class e inicialización con llaves;
lambdas y capturas; move semantics y referencias rvalue; unique_ptr y
shared_ptr para olvidarte de delete (y el adiós a auto_ptr); constexpr,
override, final y plantillas variádicas; y la nueva biblioteca: array,
unordered_map, thread, mutex y future. Cerramos con C++14: lambdas genéricas,
retorno deducido, make_unique, constexpr con bucles, literales binarios,
separador de dígitos y plantillas de variables.

Capítulos
0:00 El mismo programa en C++03 y en C++11
0:39 Por qué C++11 y qué es el C++ moderno
1:52 Escribir menos: auto, decltype, nullptr, enum class y llaves
3:33 Lambdas: funciones donde se usan
4:33 Mover en vez de copiar: rvalue references y std::move
5:43 Memoria sin delete: unique_ptr y shared_ptr
6:57 Trabajo en compilación: constexpr, override y variádicas
8:02 La biblioteca nueva: array, unordered_map, thread y future
9:07 C++14: lambdas genéricas, make_unique y más
10:17 Antes y después (y rumbo a C++17)

Todo el código del video está compilado. Código y cheat sheet: [enlace al repo]

Pregunta para ti: ¿cuál de estas novedades usas todos los días? ¿Y cuál nunca
terminaste de entender?

Próximo expediente: C++17, menos ceremonia. Suscríbete para no perdértelo.

Playlist completa: https://www.youtube.com/playlist?list=PLDec35dxaOGE

#cpp #cpp11 #programacion
```

## Episodio 4: C++17, menos ceremonia

- **Estado:** listo (`ep04/ep04.mp4`, 9:55, voz Chatterbox Multilingual por defecto).
- **Título:** `C++17: el mismo programa, sin la ceremonia de C++14 | Expediente C++ #04`
- **Alternativa A:** `Lo mejor de C++17: optional, variant y structured bindings | Expediente C++ #04`
- **Alternativa B:** `C++17 en 10 minutos: el código que ya deberías escribir | Expediente C++ #04`
- **Texto de miniatura:** `MENOS CEREMONIA`

> [!note]
> El título original prometía "de 20 líneas a 5", pero el hook real compara 16
> líneas con 15: lo que desaparece son los nombres de tipos, no las líneas. Por
> eso el título habla de ceremonia y no de líneas.

```text
El mismo programa en C++14 y en C++17: misma salida, pero sin tipos repetidos.
Así es C++17, el estándar de la "menos ceremonia".

C++17 no trajo una revolución: trajo menos código repetido. Explicado desde cero
y desde el problema que resuelve cada novedad: structured bindings, if y switch
con inicializador e if constexpr; fold expressions y CTAD; variables inline,
namespaces anidados, [[nodiscard]] y copy elision garantizada. Después, los
tipos de vocabulario optional, variant, any y string_view (y la trampa del
string_view colgante), filesystem, algoritmos paralelos y lo que se eliminó del
lenguaje.

Capítulos
0:00 El mismo programa en C++14 y en C++17
0:31 Desempaquetar y decidir: structured bindings e if
2:20 Plantillas más cortas: fold expressions y CTAD
3:48 Menos repetición: inline, namespaces, nodiscard y copy elision
5:36 Tipos de vocabulario: optional, variant, any y string_view
7:17 La biblioteca: filesystem y algoritmos paralelos
8:16 Lo que se eliminó en C++17
9:11 Antes y después (y rumbo a C++20)

Todo el código del video está compilado (GCC, -std=c++17). Código y cheat
sheet: [enlace al repo]

Pregunta para ti: ¿tu proyecto ya usa C++17 o sigue en una versión anterior?
¿Por qué?

Próximo expediente: C++20, el gran salto, con concepts, ranges, modules y
coroutines. Suscríbete para verlo.

Playlist completa: https://www.youtube.com/playlist?list=PLDec35dxaOGE

#cpp #cpp17 #programacion
```

## Episodio 5: C++20, el gran salto

- **Estado:** por generar (`prompts/ep05_cpp20.md`).
- **Título:** `C++20: el fin de los errores de template ilegibles | Expediente C++ #05`
- **Alternativa A:** `C++20 explicado: concepts, ranges, coroutines y modules | Expediente C++ #05`
- **Alternativa B:** `El mayor cambio de C++ desde C++11: así es C++20 | Expediente C++ #05`
- **Texto de miniatura:** `300 LÍNEAS → 1`

> [!note]
> Ajustar las cifras de la miniatura al error real del hook (líneas del error de
> template frente al mensaje del concept).

```text
Un error de template de cientos de líneas frente al mensaje corto de un
concept. C++20 cambió cómo se escribe y cómo se lee C++.

Repasamos las cuatro grandes novedades de C++20 desde el problema que resuelve
cada una: concepts, ranges y views, coroutines y modules. Además: el operador
nave espacial <=>, consteval y constinit, designated initializers, std::format,
std::span, jthread con stop_token, y calendario y zonas horarias en chrono.
Siempre comparado con C++17.

Capítulos
0:00 [rellenar tras el render]

Todo el código del video está compilado. Compilador y versión en el repo:
[enlace al repo]

Pregunta para ti: de concepts, ranges, coroutines y modules, ¿cuál ya usas en
producción?

Próximo expediente: C++23, C++26 y la comparación con C++17. Suscríbete para
verlo.

Playlist completa: https://www.youtube.com/playlist?list=PLDec35dxaOGE

#cpp #cpp20 #programacion
```

## Episodio 6: El expediente sigue abierto

- **Estado:** por generar (`prompts/ep06_cpp23_cpp26.md`).
- **Título:** `C++23 y C++26: así se ve el C++ de hoy frente a C++17 | Expediente C++ #06`
- **Alternativa A:** `Reflection, contracts y std::print: lo nuevo de C++23 y C++26 | Expediente C++ #06`
- **Alternativa B:** `¿Sigues escribiendo C++17? Mira lo que te estás perdiendo | Expediente C++ #06`
- **Texto de miniatura:** `C++17 → C++26`

> [!warning]
> El estado de C++26 (publicado o no por ISO) se decide en la verificación del
> episodio. Si ya está publicado, la descripción puede decirlo; si no, dejar
> "el estándar que viene".

```text
El mismo programa pequeño, más corto y más claro de C++17 a C++23. Y lo que
llega con C++26: reflection, contracts y más.

C++23: import std, std::print, std::expected, deducing this, if consteval,
operator[] multidimensional, mdspan, flat_map, std::generator, ranges::to,
views::zip y stacktrace. C++26: reflection, contracts, std::execution, pack
indexing, la variable _, inplace_vector, simd, linalg, hazard pointers, RCU y
#embed, con su estado real verificado. Cerramos con un mismo programa en C++17,
C++20 y C++23, y qué se considera código moderno hoy.

Capítulos
0:00 [rellenar tras el render]

Todo el código del video está compilado. Código y fuentes: [enlace al repo]

Pregunta para ti: ¿qué novedad de C++26 esperas más: reflection o contracts?

Próximo expediente: de la terminal a tu app, con Makefile, CMake e import std.
Suscríbete para verlo.

Playlist completa: https://www.youtube.com/playlist?list=PLDec35dxaOGE

#cpp #cpp23 #cpp26
```

## Episodio 7: Armando el caso, de la terminal a tu app

- **Estado:** por generar (`prompts/ep07_terminal_a_tu_app.md`).
- **Título:** `De terminal vacía a app en C++: Makefile vs CMake | Expediente C++ #07`
- **Alternativa A:** `Cómo compilar un proyecto C++ de verdad en Ubuntu (paso a paso) | Expediente C++ #07`
- **Alternativa B:** `CMake explicado línea por línea (y cuándo basta un Makefile) | Expediente C++ #07`
- **Texto de miniatura:** `UN SOLO COMANDO`

```text
Una terminal vacía y la promesa de terminar con una app en C++ que se compila
con un solo comando. Paso a paso, en Ubuntu 24.04.

Instalamos compilador, make, cmake, ninja y gdb; compilamos a mano viendo cada
paso (preprocesar, compilar y enlazar); armamos un gestor de tareas en consola
con include/, src/ y tests/; y lo construimos dos veces: con un Makefile y con
CMakeLists.txt, línea por línea. Después: cuándo usar cada uno, Debug vs
Release, warnings, sanitizers y gdb, y #include frente a módulos propios e
import std.

Capítulos
0:00 [rellenar tras el render]

Todo lo que ves se probó desde cero en un contenedor limpio de Ubuntu 24.04.
Proyecto completo: [enlace al repo]

Pregunta para ti: ¿Makefile o CMake? ¿Cuál usas y por qué?

Próximo expediente: los aliados, los frameworks y librerías de C++ por caso de
uso. Suscríbete para el cierre de la serie.

Playlist completa: https://www.youtube.com/playlist?list=PLDec35dxaOGE

#cpp #cmake #programacion
```

## Episodio 8: Los aliados

- **Estado:** por generar (`prompts/ep08_frameworks_librerias.md`).
- **Título:** `Las mejores librerías de C++ según lo que quieras crear | Expediente C++ #08`
- **Alternativa A:** `Qt, SDL, Boost, OpenCV…: qué librería de C++ usar y cuándo | Expediente C++ #08`
- **Alternativa B:** `No reinventes la rueda en C++: frameworks por caso de uso | Expediente C++ #08`
- **Texto de miniatura:** `A MANO vs LIBRERÍA`

> [!note]
> Cambiar los nombres de la alternativa A y de la descripción por los aliados
> que entren de verdad al video (el resto va al cheat sheet).

```text
El mismo problema resuelto a mano y con una librería. Qué librería de C++ usar
para escritorio, juegos, web, pruebas, ciencia e IA, y cómo traerla a tu
proyecto.

Cómo elegir una librería (caso de uso, mantenimiento, licencia e integración) y
los aliados de C++ agrupados por caso de uso, cada uno con un ejemplo mínimo
compilado: escritorio y UI, juegos y multimedia, web y red, utilidades, pruebas,
y ciencia, visión e IA. Después, cómo integrarlos con vcpkg y Conan sobre el
CMake del episodio 7. Y para cerrar la serie: los 8 expedientes en una ficha
cada uno.

Capítulos
0:00 [rellenar tras el render]

Versiones y licencias verificadas en las fuentes oficiales de cada proyecto.
Cheat sheet con todas las librerías: [enlace al repo]

Pregunta para ti: ¿qué librería de C++ no puede faltar en tu proyecto?

Este es el último expediente de la serie. Si te sirvió, suscríbete y comparte la
playlist con alguien que esté aprendiendo C++.

Playlist completa: https://www.youtube.com/playlist?list=PLDec35dxaOGE

#cpp #programacion #cplusplus
```

## Antes de publicar

- Sustituir `[enlace al repo]` (la playlist ya está enlazada).
- Rellenar los capítulos de ep05-ep08 con `video/timing.json` de cada episodio
  (inicio de cada escena) y revisar que el primero sea `0:00`.
- Cotejar cada descripción con el guion final: quitar temas que no entraron y
  ajustar las cifras del título o la miniatura (ep05) a lo que muestra el video.
- Tras publicar el siguiente episodio, editar la descripción del anterior para
  enlazarlo en la línea "Próximo expediente".

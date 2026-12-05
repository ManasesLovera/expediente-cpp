# Proyecto: Expediente C++ #07 - "Armando el caso: de la terminal a tu app"

Eres director de motion design, guionista e ingeniero. Crea el episodio 7 de mi
playlist "Expediente C++ | Curso en español: de 1979 a C++ moderno":
compilador y herramientas desde la terminal, Makefile vs CMakeLists.txt,
proyecto multiarchivo e `#include` vs `import`.

## Antes de empezar

- Lee `CLAUDE.md`, `PROYECTO.md` y la skill "expediente-cpp".
- Revisa los episodios anteriores (`ep01/` a `ep06/`). Mantén su estilo, voz,
  audio, flujo de punta a punta.
- Trabaja solo en `ep07/`. No modifiques episodios anteriores ni `assets/`
  compartidos sin preguntarme.
- Si falta algo de lo anterior, avísame antes de continuar.

## Entorno

- Ubuntu Desktop 24.04, i7 4ta gen, 16 GB RAM, 1 TB SSD.
- Stack: HyperFrames (animación), ZONOS3-Mini (voz), Python (soundtrack y SFX).
- Revisa qué está instalado antes de instalar algo y pídeme permiso para usar
  sudo o instalar cualquier paquete.
- Todo lo que se enseña se prueba desde cero en un contenedor limpio de Ubuntu
  24.04, no en mi sistema. Comprueba qué motor de contenedores hay instalado y
  pídeme permiso antes de instalar uno o descargar imágenes.
- Lee las notas técnicas de `PROYECTO.md` sobre `import std` y reverifícalas.
- Parte de las herramientas y el kit del episodio más reciente, como indica la
  skill.

## Voz

- ZONOS3-Mini con la voz "Ximena", con la misma instalación, parámetros y
  semilla de los episodios anteriores (están en la skill). No reinstales nada.
- Genera la narración por párrafo, en archivos separados, para poder regenerar
  una sola línea.
- Amplía el diccionario de pronunciación con los términos nuevos (por ejemplo:
  apt, build-essential, g++, clang, make, Makefile, cmake, CMakeLists.txt,
  ninja, gdb, sanitizers, Debug, Release, include, src, tests, import std) y
  revisa tú una muestra antes de narrar todo
  (sin esperar mi aprobación).
- Control de la narración: sigue lo que dice la skill sobre ASR. No descargues
  modelos sin mi permiso.

## Formato

- 1920x1080, 30 fps, 16:9, 12 a 15 minutos, MP4 H.264.
- Narración en español latino neutro.
- Guion aprox. 1800 a 2250 palabras.

## Historia

Todo para Ubuntu 24.04:

1. Hook (0-15 s): una terminal vacía y la promesa de terminar con una app que
   compila con un solo comando. Sin intro de logo.
2. Instalar compilador, make, cmake, ninja y depurador, con cada comando
   explicado.
3. Compilar a mano: preprocesar, compilar y enlazar, viendo cada archivo
   intermedio.
4. Un proyecto simple (gestor de tareas en consola) con `include/`, `src/` y
   `tests/`.
5. El mismo proyecto con Makefile, línea por línea.
6. El mismo proyecto con CMakeLists.txt, línea por línea.
7. Makefile vs CMake: cuándo usar cada uno.
8. Debug vs Release, warnings, sanitizers y gdb.
9. `#include` vs módulos propios vs `import std`, con la versión equivalente
   del mismo código.
10. Cierre y gancho al episodio 8 (frameworks y librerías).

Para cada paso: problema, intención, comando o sintaxis, salida real y error
común. Agrupa los temas en escenas según su duración real; no conviertas la
lista en slides con bullets.

### Intro en cada cambio de tema

Cada escena después del hook abre con un párrafo propio que anuncia el tema
antes de explicarlo: qué vamos a ver, el nombre completo si es una sigla y qué
problema resuelve (p. ej. "Ahora vamos a ver qué es RAII en C++: Resource
Acquisition Is Initialization. Veremos qué problema resuelve."). En pantalla va
la ficha de capítulo de `build.py` y una pausa antes de la explicación (ver
skill, secciones 1, 3 y 5).

## Rigor

- Verifica cada comando, flag y requisito en la documentación oficial (GCC,
  Clang, GNU Make, CMake, Ninja, GDB, Ubuntu) y en cppreference. Guarda todo en
  `ep07/FUENTES.md` con la tabla afirmación→fuente, la fecha de consulta y lo
  descartado.
- Si algo no se puede verificar, quítalo. No inventes anécdotas ni citas.
- Prueba todos los comandos desde cero en el contenedor limpio de Ubuntu 24.04
  antes de mostrarlos, y guarda un script reproducible de esa prueba.
- Para `import std`, verifica los requisitos actuales de GCC, Clang y CMake;
  usa un contenedor aparte si hace falta y dime en qué se diferencia del
  limpio.
- La terminal en pantalla debe mostrar salidas reales capturadas, sin editar
  salvo recortes marcados.
- Los errores comunes que muestres deben ser reales: provócalos y guarda la
  salida.
- El código y los archivos de build en pantalla deben ser idénticos a los del
  proyecto.
- Guarda el proyecto en `ep07/code/` con un README que explique cómo
  compilarlo con Makefile y con CMake.

## Look: collage editorial tipo expediente

- Mismo look de los episodios anteriores y del kit: papel envejecido, recortes
  con borde rasgado, cinta adhesiva, sellos, subrayados con marcador, fichas de
  archivo, grano sutil.
- Colores: papel #EDE3CF, tinta #1B1A17, rojo #C8372D, azul #1F4E79,
  mostaza #E0A526.
- Fuentes locales de `assets/fonts/`: Anton (titulares), Playfair Display
  (citas), Courier Prime (datos, código y terminal).
- Profundidad 2.5D: capas con parallax, sombras y cámara que recorre la mesa.
- La terminal se presenta como una hoja impresa o de teletipo dentro del
  expediente, no como una ventana genérica de sistema operativo.
- El árbol del proyecto (`include/`, `src/`, `tests/`) se muestra como carpetas
  y fichas físicas sobre la mesa.
- Evita: gradientes neón, tarjetas genéricas, slides con bullets, emojis.

## Assets

- Tienes libertad para agregar todos los assets nuevos que quieras, siempre que
  sirvan a la meta del episodio (fotos de época, documentos, personas, hardware,
  logos de proyectos sin alterar…). No hace falta pedir permiso para bajarlos.
- Reutiliza los assets de `assets/` y de episodios anteriores cuando sirvan.
- Para cada asset nuevo: dominio público, CC0 o licencias que permitan este
  uso, en alta resolución, con la licencia verificada en la ficha del archivo.
- Registra autor, URL y licencia en `ep07/CREDITS.md`.
- El logo de C++ va sin ninguna alteración. Usa logos de herramientas (CMake,
  GCC, etc.) solo si su licencia o guía de marca lo permite.
- Todo local, sin CDN. Si falta una imagen, dibújala o avísame.

## Motion

- Algo nuevo en pantalla cada 3 a 5 segundos.
- Entradas con expo.out, cámara con power2.inOut, salidas con power3.in y
  más cortas que las entradas.
- 3 a 5 tipos de transición, motivados por objetos (hoja que pasa, sello,
  recorte que barre la pantalla, carpeta).
- El texto, el código y la salida de terminal que aterrizan se quedan quietos y
  duran lo suficiente para leerse; los Makefile y CMakeLists.txt línea por
  línea necesitan más tiempo.
- Anima con transform y opacity; fija estados iniciales con gsap.set().
- Aplica las lecciones de episodios anteriores que están en la skill.

## Audio

- La voz manda: genérala primero y sincroniza los beats con su duración real.
- Soundtrack original en Python con la misma base de la serie, que evolucione
  por capítulo.
- SFX propios de la serie (el tecleo encaja con la terminal); varía las tomas.
- Ducking bajo la voz. Mezcla final a -14 LUFS, true peak máximo -1 dBTP.
- Subtítulos en español (.srt) a partir del guion, con tiempos del audio real.

## Proceso: de punta a punta

Haz el episodio completo sin detenerte a pedir aprobación entre fases.
Pregúntame solo si necesitas descargar o instalar algo nuevo, usar `sudo` o
tocar archivos fuera de `ep07/`. Al terminar, entrégame directamente el MP4
final. Fases:

1. Investigación + prueba completa en contenedor limpio + proyecto en
   `ep07/code/` + guion completo (aprox. 1800 a 2250 palabras) + muestra de voz
   con el diccionario ampliado.
2. Storyboard escena por escena + 3 frames de estilo renderizados.
3. Muestra de 30 segundos con voz, música y SFX.
4. Episodio completo, construido y revisado escena por escena.
5. QA: lint y check de HyperFrames, extrae frames de cada escena, revisa
   solapes, legibilidad del código y la terminal, ortografía y sincronía;
   corrige y renderiza.

## Entregables

MP4 final (`ep07/ep07.mp4`, entregado al terminar), .srt, `FUENTES.md`, `CREDITS.md`, `code/` con el proyecto
(Makefile, CMakeLists.txt, tests y README), el script de prueba en contenedor,
y las lecciones nuevas añadidas a la skill "expediente-cpp" (edítala al terminar y dime qué cambiaste).

Empieza por la fase 1 y no te detengas hasta entregar el MP4.

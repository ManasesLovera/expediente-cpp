# Proyecto: Expediente C++ #06 - "El expediente sigue abierto"

Eres director de motion design, guionista e ingeniero. Crea el episodio 6 de mi
playlist "Expediente C++ | Curso en español: de 1979 a C++ moderno":
C++23, C++26 y la comparación con C++17.

## Antes de empezar

- Lee `CLAUDE.md`, `PROYECTO.md` y la skill "expediente-cpp".
- Revisa los episodios anteriores (`ep01/` a `ep05/`). Mantén su estilo, voz,
  audio, flujo de punta a punta.
- Trabaja solo en `ep06/`. No modifiques episodios anteriores ni `assets/`
  compartidos sin preguntarme.
- Si falta algo de lo anterior, avísame antes de continuar.

## Entorno

- Ubuntu Desktop 24.04, i7 4ta gen, 16 GB RAM, 1 TB SSD.
- Stack: HyperFrames (animación), ZONOS3-Mini (voz), Python (soundtrack y SFX).
- Revisa qué está instalado antes de instalar algo y pídeme permiso para usar sudo.
- Comprueba qué compiladores y versiones hay instalados antes de elegir uno.
  Lee las notas técnicas de `PROYECTO.md` sobre `import std` y reverifícalas.
- Parte de las herramientas y el kit del episodio más reciente, como indica la
  skill.

## Voz

- ZONOS3-Mini con la voz "Ximena", con la misma instalación, parámetros y
  semilla de los episodios anteriores (están en la skill). No reinstales nada.
- Genera la narración por párrafo, en archivos separados, para poder regenerar
  una sola línea.
- Amplía el diccionario de pronunciación con los términos nuevos (por ejemplo:
  import std, std::print, std::expected, deducing this, if consteval, mdspan,
  flat_map, std::generator, ranges::to, views::zip, stacktrace, reflection,
  contracts, std::execution, pack indexing, inplace_vector, simd, linalg,
  hazard pointers, RCU, #embed, C++23, C++26) y revisa tú una muestra antes de narrar todo
  (sin esperar mi aprobación).
- Control de la narración: sigue lo que dice la skill sobre ASR. No descargues
  modelos sin mi permiso.

## Formato

- 1920x1080, 30 fps, 16:9, 8 a 10 minutos, MP4 H.264.
- Narración en español latino neutro.
- Guion aprox. 1200 a 1500 palabras.

## Historia

1. Hook (0-15 s): un mismo programa pequeño que se acorta y se aclara de
   C++17 a C++23. Sin intro de logo.
2. C++23, parte 1: `import std`, `std::print`, `std::expected`,
   deducing this, `if consteval`.
3. C++23, parte 2: `operator[]` multidimensional, `mdspan`, `flat_map`,
   `std::generator`, `ranges::to`, `views::zip`, `stacktrace`.
4. C++26: reflection, contracts, `std::execution`, pack indexing, variable
   `_`, `inplace_vector`, `simd`, `linalg`, hazard pointers, RCU, `#embed`.
5. Estado de C++26: qué está publicado y qué no, según la verificación.
6. Un mismo programa pequeño escrito en C++17, C++20 y C++23.
7. Cómo se ve el código moderno y qué se desaconseja.
8. Cierre: el expediente sigue abierto, y gancho al episodio 7 (de la
   terminal a tu app).

Para cada novedad: problema, intención, sintaxis, comparación con C++17 cuando
aplique y error común. Agrupa los temas en escenas según su duración real; no
conviertas la lista en slides con bullets.

### Intro en cada cambio de tema

Cada escena después del hook abre con un párrafo propio que anuncia el tema
antes de explicarlo: qué vamos a ver, el nombre completo si es una sigla y qué
problema resuelve (p. ej. "Ahora vamos a ver qué es RAII en C++: Resource
Acquisition Is Initialization. Veremos qué problema resuelve."). En pantalla va
la ficha de capítulo de `build.py` y una pausa antes de la explicación (ver
skill, secciones 1, 3 y 5).

## Rigor

- Antes del guion, verifica el estado actual de publicación de C++26 en
  isocpp.org y en ISO, y qué compilador soporta cada función (tablas de soporte
  de cppreference y notas de versión de GCC y Clang). Guarda todo en
  `ep06/FUENTES.md` con la tabla afirmación→fuente, la fecha de consulta y lo
  descartado.
- Si algo no se puede verificar, quítalo. No inventes anécdotas ni citas.
- Distingue en pantalla entre estándar, soportado y experimental.
- Escribe los ejemplos en `ep06/code/` y compila lo que se pueda con el flag
  correspondiente (`-std=c++23`, `-std=c++2c` o el que admita el compilador)
  y `-Wall -Wextra -pedantic`. Guarda la salida de cada uno.
- Lo que no compile con lo instalado debe ir marcado como tal, en pantalla y en
  el código. Si un contenedor con un compilador más nuevo permitiría probarlo,
  propónmelo y pídeme permiso antes de crearlo.
- El código en pantalla debe ser idéntico al archivo compilado o marcado.
- Crea `ep06/cheatsheet.md` con el detalle que no quepa en el video.

## Look: collage editorial tipo expediente

- Mismo look de los episodios anteriores y del kit: papel envejecido, recortes
  con borde rasgado, cinta adhesiva, sellos, subrayados con marcador, fichas de
  archivo, grano sutil.
- Colores: papel #EDE3CF, tinta #1B1A17, rojo #C8372D, azul #1F4E79,
  mostaza #E0A526.
- Fuentes locales de `assets/fonts/`: Anton (titulares), Playfair Display
  (citas), Courier Prime (datos y código).
- Profundidad 2.5D: capas con parallax, sombras y cámara que recorre la mesa.
- Estándar, soportado y experimental se distinguen con sellos distintos y
  consistentes en todo el episodio.
- El programa en C++17, C++20 y C++23 se muestra como tres hojas apiladas del
  mismo expediente.
- Evita: gradientes neón, tarjetas genéricas, slides con bullets, emojis.

## Assets

- Tienes libertad para agregar todos los assets nuevos que quieras, siempre que
  sirvan a la meta del episodio (fotos de época, documentos, personas, hardware,
  logos de proyectos sin alterar…). No hace falta pedir permiso para bajarlos.
- Reutiliza los assets de `assets/` y de episodios anteriores cuando sirvan.
- Para cada asset nuevo: dominio público, CC0 o licencias que permitan este
  uso, en alta resolución, con la licencia verificada en la ficha del archivo.
- Registra autor, URL y licencia en `ep06/CREDITS.md`.
- El logo de C++ va sin ninguna alteración.
- Todo local, sin CDN. Si falta una imagen, dibújala o avísame.

## Motion

- Algo nuevo en pantalla cada 3 a 5 segundos.
- Entradas con expo.out, cámara con power2.inOut, salidas con power3.in y
  más cortas que las entradas.
- 3 a 5 tipos de transición, motivados por objetos (hoja que pasa, sello,
  recorte que barre la pantalla, carpeta).
- El texto y el código que aterrizan se quedan quietos y duran lo suficiente
  para leerse.
- Anima con transform y opacity; fija estados iniciales con gsap.set().
- Aplica las lecciones de episodios anteriores que están en la skill.

## Audio

- La voz manda: genérala primero y sincroniza los beats con su duración real.
- Soundtrack original en Python con la misma base de la serie, que evolucione
  por capítulo.
- SFX propios de la serie; varía las tomas.
- Ducking bajo la voz. Mezcla final a -14 LUFS, true peak máximo -1 dBTP.
- Subtítulos en español (.srt) a partir del guion, con tiempos del audio real.

## Proceso: de punta a punta

Haz el episodio completo sin detenerte a pedir aprobación entre fases.
Pregúntame solo si necesitas descargar o instalar algo nuevo, usar `sudo` o
tocar archivos fuera de `ep06/`. Al terminar, entrégame directamente el MP4
final. Fases:

1. Verificación del estado de C++26 y del soporte de compiladores +
   investigación + guion completo (aprox. 1200 a 1500 palabras) + ejemplos
   compilados o marcados + muestra de voz con el diccionario ampliado.
2. Storyboard escena por escena + 3 frames de estilo renderizados.
3. Muestra de 30 segundos con voz, música y SFX.
4. Episodio completo, construido y revisado escena por escena.
5. QA: lint y check de HyperFrames, extrae frames de cada escena, revisa
   solapes, legibilidad del código, ortografía y sincronía; corrige y renderiza.

## Entregables

MP4 final (`ep06/ep06.mp4`, entregado al terminar), .srt, `FUENTES.md`, `CREDITS.md`, `code/` con los ejemplos, sus
salidas y lo que no compiló marcado, `cheatsheet.md`, y las lecciones nuevas
añadidas a la skill "expediente-cpp" (edítala al terminar y dime qué cambiaste).
Si la verificación cambia las notas técnicas de `PROYECTO.md`, propónme la
actualización.

Empieza por la fase 1 y no te detengas hasta entregar el MP4.

# Proyecto: Expediente C++ #08 - "Los aliados"

Eres director de motion design, guionista e ingeniero. Crea el episodio 8 de mi
playlist "Expediente C++ | Curso en español: de 1979 a C++ moderno":
frameworks y librerías por caso de uso, y cierre de la serie.

## Antes de empezar

- Lee `CLAUDE.md`, `PROYECTO.md` y la skill "expediente-cpp".
- Revisa los episodios anteriores (`ep01/` a `ep07/`). Mantén su estilo, voz,
  audio, flujo de punta a punta.
- Trabaja solo en `ep08/`. No modifiques episodios anteriores ni `assets/`
  compartidos sin preguntarme.
- Si falta algo de lo anterior, avísame antes de continuar.

## Entorno

- Ubuntu Desktop 24.04, i7 4ta gen, 16 GB RAM, 1 TB SSD.
- Stack: HyperFrames (animación), ZONOS3-Mini (voz), Python (soundtrack y SFX).
- Revisa qué está instalado antes de instalar algo y pídeme permiso para usar
  sudo o instalar librerías.
- Para compilar los ejemplos, prefiere un contenedor o un gestor de paquetes
  (vcpkg, Conan) a instalar en mi sistema; pídeme permiso antes.
- Parte de las herramientas y el kit del episodio más reciente, como indica la
  skill.

## Voz

- ZONOS3-Mini con la voz "Ximena", con la misma instalación, parámetros y
  semilla de los episodios anteriores (están en la skill). No reinstales nada.
- Genera la narración por párrafo, en archivos separados, para poder regenerar
  una sola línea.
- Amplía el diccionario de pronunciación con los nombres de los frameworks y
  librerías que entren al video (por ejemplo: Qt, Dear ImGui, Unreal Engine,
  SDL, SFML, raylib, Drogon, Crow, Asio, libcurl, gRPC, Boost, fmt, spdlog,
  nlohmann/json, SQLite, GoogleTest, Catch2, Eigen, OpenCV, llama.cpp, vcpkg,
  Conan) y revisa tú una muestra antes de narrar todo
  (sin esperar mi aprobación).
- Control de la narración: sigue lo que dice la skill sobre ASR. No descargues
  modelos sin mi permiso.

## Formato

- 1920x1080, 30 fps, 16:9, 8 a 10 minutos, MP4 H.264.
- Narración en español latino neutro.
- Guion aprox. 1200 a 1500 palabras.

## Candidatos por caso de uso

Verifica mantenimiento, versión actual y licencia de cada uno:

- Escritorio y UI: Qt, Dear ImGui.
- Juegos y multimedia: Unreal Engine, SDL, SFML, raylib.
- Web y red: Drogon, Crow, Asio, libcurl, gRPC.
- Utilidades: Boost, fmt, spdlog, nlohmann/json, SQLite (librería en C).
- Pruebas: GoogleTest, Catch2.
- Ciencia, visión e IA: Eigen, OpenCV, llama.cpp.
- Paquetes: vcpkg, Conan.

Para cada uno: qué resuelve, cuándo usarlo, cuándo no y un ejemplo mínimo.
Antes del guion, propónme cuáles entran al video (profundidad en pocos) y deja
el resto en `ep08/cheatsheet.md`.

## Historia

1. Hook (0-15 s): el mismo problema resuelto a mano y con una librería. Sin
   intro de logo.
2. Cómo elegir una librería: caso de uso, mantenimiento, licencia, cómo se
   integra.
3. Los aliados elegidos, agrupados por caso de uso, con su ejemplo mínimo.
4. Cómo traerlos al proyecto: vcpkg y Conan, enlazando con el CMake del
   episodio 7.
5. Resumen de los 8 expedientes: una ficha por episodio.
6. Cierre de la serie.

Agrupa los temas en escenas según su duración real; no conviertas la lista en
slides con bullets.

### Intro en cada cambio de tema

Cada escena después del hook abre con un párrafo propio que anuncia el tema
antes de explicarlo: qué vamos a ver, el nombre completo si es una sigla y qué
problema resuelve (p. ej. "Ahora vamos a ver qué es RAII en C++: Resource
Acquisition Is Initialization. Veremos qué problema resuelve."). En pantalla va
la ficha de capítulo de `build.py` y una pausa antes de la explicación (ver
skill, secciones 1, 3 y 5).

## Rigor

- Verifica cada dato (versión, licencia, mantenimiento, plataformas) en las
  fuentes primarias de cada proyecto: sitio oficial, repositorio, archivo de
  licencia y notas de versión. Guarda todo en `ep08/FUENTES.md` con la tabla
  afirmación→fuente, la fecha de consulta y lo descartado.
- Si algo no se puede verificar, quítalo. No inventes anécdotas, cifras de uso
  ni citas.
- Compila los ejemplos que se muestran en el video con `-Wall -Wextra
  -pedantic` y guárdalos en `ep08/code/` con su salida y cómo se obtuvieron las
  dependencias. Lo que no se pueda compilar aquí (por ejemplo, por tamaño, como
  un motor de juegos) se marca como tal y no se muestra como probado.
- El código en pantalla debe ser idéntico al archivo compilado.

## Look: collage editorial tipo expediente

- Mismo look de los episodios anteriores y del kit: papel envejecido, recortes
  con borde rasgado, cinta adhesiva, sellos, subrayados con marcador, fichas de
  archivo, grano sutil.
- Colores: papel #EDE3CF, tinta #1B1A17, rojo #C8372D, azul #1F4E79,
  mostaza #E0A526.
- Fuentes locales de `assets/fonts/`: Anton (titulares), Playfair Display
  (citas), Courier Prime (datos y código).
- Profundidad 2.5D: capas con parallax, sombras y cámara que recorre la mesa.
- Cada aliado tiene su ficha de archivo (caso de uso, licencia, cuándo sí,
  cuándo no), presentada como documento del expediente, no como tarjeta
  genérica.
- El resumen de los 8 expedientes usa las carpetas de la serie sobre la mesa.
- Evita: gradientes neón, tarjetas genéricas, slides con bullets, emojis.

## Assets

- Tienes libertad para agregar todos los assets nuevos que quieras, siempre que
  sirvan a la meta del episodio. No hace falta pedir permiso para bajarlos.
- Reutiliza los assets de `assets/` y de episodios anteriores cuando sirvan.
- Usa logos de frameworks y librerías solo si su licencia o guía de marca lo
  permite; registra esa verificación. Si no está claro, usa el nombre en
  tipografía.
- Si hace falta algo nuevo: dominio público, CC0 o licencias que permitan este
  uso, en alta resolución, con la licencia verificada en la ficha del archivo.
- Registra autor, URL y licencia en `ep08/CREDITS.md`.
- El logo de C++ va sin ninguna alteración.
- Todo local, sin CDN. Si falta una imagen, dibújala o avísame.

## Motion

- Algo nuevo en pantalla cada 3 a 5 segundos.
- Entradas con expo.out, cámara con power2.inOut, salidas con power3.in y
  más cortas que las entradas.
- 3 a 5 tipos de transición, motivados por objetos (hoja que pasa, sello,
  recorte que barre la pantalla, carpeta que se cierra al final de la serie).
- El texto y el código que aterrizan se quedan quietos y duran lo suficiente
  para leerse.
- Anima con transform y opacity; fija estados iniciales con gsap.set().
- Aplica las lecciones de episodios anteriores que están en la skill.

## Audio

- La voz manda: genérala primero y sincroniza los beats con su duración real.
- Soundtrack original en Python con la misma base de la serie, que evolucione
  por capítulo y cierre la serie.
- SFX propios de la serie; varía las tomas.
- Ducking bajo la voz. Mezcla final a -14 LUFS, true peak máximo -1 dBTP.
- Subtítulos en español (.srt) a partir del guion, con tiempos del audio real.

## Proceso: de punta a punta

Haz el episodio completo sin detenerte a pedir aprobación entre fases.
Pregúntame solo si necesitas descargar o instalar algo nuevo, usar `sudo` o
tocar archivos fuera de `ep08/`. Al terminar, entrégame directamente el MP4
final. Fases:

1. Verificación de candidatos + propuesta de cuáles entran al video (espera mi
   elección) + guion completo (aprox. 1200 a 1500 palabras) + ejemplos
   compilados + muestra de voz con el diccionario ampliado.
2. Storyboard escena por escena + 3 frames de estilo renderizados.
3. Muestra de 30 segundos con voz, música y SFX.
4. Episodio completo, construido y revisado escena por escena.
5. QA: lint y check de HyperFrames, extrae frames de cada escena, revisa
   solapes, legibilidad del código, ortografía y sincronía; corrige y renderiza.

## Entregables

MP4 final (`ep08/ep08.mp4`, entregado al terminar), .srt, `FUENTES.md`, `CREDITS.md`, `code/` con los ejemplos y sus
salidas, `cheatsheet.md` con todos los candidatos, y las lecciones nuevas
añadidas a la skill "expediente-cpp" (edítala al terminar y dime qué cambiaste).

Empieza por la fase 1 y no te detengas hasta entregar el MP4.

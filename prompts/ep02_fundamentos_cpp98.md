# Proyecto: Expediente C++ #02 - "Las piezas del lenguaje"

Eres director de motion design, guionista e ingeniero. Crea el episodio 2 de mi
playlist "Expediente C++ | Curso en español: de 1979 a C++ moderno":
fundamentos del lenguaje y C++98/03.

## Antes de empezar

- Lee `CLAUDE.md`, `PROYECTO.md` y la skill "expediente-cpp".
- Revisa el episodio 1 (`ep01/`): es la implementación de referencia. Mantén su
  estilo, voz, audio, flujo de punta a punta.
- Trabaja solo en `ep02/`. No modifiques episodios anteriores ni `assets/`
  compartidos sin preguntarme.
- Si falta algo de lo anterior (archivos, skill, episodio 1 aprobado), avísame
  antes de continuar.

## Entorno

- Ubuntu Desktop 24.04, i7 4ta gen, 16 GB RAM, 1 TB SSD.
- Stack: HyperFrames (animación), ZONOS3-Mini (voz), Python (soundtrack y SFX).
- Revisa qué está instalado antes de instalar algo y pídeme permiso para usar sudo.
- Copia `ep01/tools/` y `ep01/video/src/kit.*` a `ep02/` como punto de partida,
  como indica la skill.

## Voz

- ZONOS3-Mini con la voz "Ximena", con la misma instalación, parámetros y
  semilla que el episodio 1 (están en la skill). No reinstales nada.
- Genera la narración por párrafo, en archivos separados, para poder regenerar
  una sola línea (`tools/narrar.sh`).
- Amplía el diccionario de pronunciación con los términos nuevos del episodio
  (por ejemplo: main, std::cout, new/delete, const, namespace, template, STL,
  iterator, RAII, C++98, C++03, -std=c++98) y revisa tú una muestra antes de narrar todo
  (sin esperar mi aprobación).
- Control de la narración: sigue lo que dice la skill sobre ASR. No descargues
  modelos sin mi permiso.

## Formato

- 1920x1080, 30 fps, 16:9, 10 a 12 minutos, MP4 H.264.
- Narración en español latino neutro.
- Guion aprox. 1500 a 1800 palabras.

## Historia

1. Hook (0-15 s): un programa que compila y aun así falla, o una fuga de
   memoria; la idea de que cada pieza del lenguaje existe por un problema. Sin
   intro de logo.
2. Anatomía de un programa: `main`, compilación y enlace.
3. Tipos, variables, operadores, control de flujo, funciones y sobrecarga.
4. Arrays, punteros, referencias, `const`, memoria dinámica (`new`/`delete`).
5. Clases: constructores, destructores, herencia, polimorfismo, funciones
   virtuales.
6. Namespaces, excepciones y templates.
7. STL: contenedores, iteradores y algoritmos.
8. RAII: qué problema resuelve.
9. C++98: qué estandarizó. C++03: qué corrigió.
10. Cierre: los dolores que prepararon C++11, y gancho al episodio 3.

Para cada tema: problema, intención, sintaxis, ejemplo y error común.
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

- Verifica cada función, comportamiento y versión en cppreference y fuentes
  primarias (isocpp.org, stroustrup.com, documentos del comité). Guarda todo en
  `ep02/FUENTES.md` con la tabla afirmación→fuente y lo descartado.
- Si algo no se puede verificar, quítalo. No inventes anécdotas ni citas.
- Escribe los ejemplos en `ep02/code/` y compílalos con `-std=c++98` o
  `-std=c++03` y `-Wall -Wextra -pedantic`. Guarda la salida de cada uno.
- Los errores comunes que muestres deben ser reales: compílalos o ejecútalos y
  guarda el mensaje del compilador o la salida.
- El código en pantalla debe ser idéntico al archivo compilado.
- Crea `ep02/cheatsheet.md` con el detalle que no quepa en el video.

## Look: collage editorial tipo expediente

- Mismo look del episodio 1 y del kit: papel envejecido, recortes con borde
  rasgado, cinta adhesiva, sellos, subrayados con marcador, fichas de archivo,
  grano sutil.
- Colores: papel #EDE3CF, tinta #1B1A17, rojo #C8372D, azul #1F4E79,
  mostaza #E0A526.
- Fuentes locales de `assets/fonts/`: Anton (titulares), Playfair Display
  (citas), Courier Prime (datos y código).
- Profundidad 2.5D: capas con parallax, sombras y cámara que recorre la mesa.
- El código es protagonista: muéstralo en fichas o hojas mecanografiadas,
  con subrayados y anotaciones a mano, no en un editor genérico.
- Evita: gradientes neón, tarjetas genéricas, slides con bullets, emojis.

## Assets

- Reutiliza los assets de `assets/` y del episodio 1 cuando sirvan.
- Si hace falta algo nuevo: dominio público, CC0 o licencias que permitan este
  uso, en alta resolución, con la licencia verificada en la ficha del archivo.
- Registra autor, URL y licencia en `ep02/CREDITS.md`.
- El logo de C++ va sin ninguna alteración.
- Todo local, sin CDN. Si falta una imagen, dibújala o avísame.

## Motion

- Algo nuevo en pantalla cada 3 a 5 segundos.
- Entradas con expo.out, cámara con power2.inOut, salidas con power3.in y
  más cortas que las entradas.
- 3 a 5 tipos de transición, motivados por objetos (hoja que pasa, sello,
  recorte que barre la pantalla, carpeta).
- El texto y el código que aterrizan se quedan quietos y duran lo suficiente
  para leerse; el código largo necesita más tiempo en pantalla.
- Anima con transform y opacity; fija estados iniciales con gsap.set().
- Aplica las lecciones del episodio 1 que están en la skill.

## Audio

- La voz manda: genérala primero y sincroniza los beats con su duración real.
- Soundtrack original en Python con la misma base del episodio 1, que
  evolucione por capítulo.
- SFX propios del episodio 1 (papel, sello, máquina de escribir, cinta,
  whoosh); varía las tomas.
- Ducking bajo la voz. Mezcla final a -14 LUFS, true peak máximo -1 dBTP.
- Subtítulos en español (.srt) a partir del guion, con tiempos del audio real.

## Proceso: de punta a punta

Haz el episodio completo sin detenerte a pedir aprobación entre fases.
Pregúntame solo si necesitas descargar o instalar algo nuevo, usar `sudo` o
tocar archivos fuera de `ep02/`. Al terminar, entrégame directamente el MP4
final. Fases:

1. Investigación + guion completo (aprox. 1500 a 1800 palabras) + ejemplos
   compilados + muestra de voz con el diccionario ampliado.
2. Storyboard escena por escena + 3 frames de estilo renderizados.
3. Muestra de 30 segundos con voz, música y SFX.
4. Episodio completo, construido y revisado escena por escena.
5. QA: lint y check de HyperFrames, extrae frames de cada escena, revisa
   solapes, legibilidad del código, ortografía y sincronía; corrige y renderiza.

## Entregables

MP4 final (`ep02/ep02.mp4`, entregado al terminar), .srt, `FUENTES.md`, `CREDITS.md`, `code/` con los ejemplos y sus
salidas, `cheatsheet.md`, y las lecciones nuevas añadidas a la skill
"expediente-cpp" (edítala al terminar y dime qué cambiaste).

Empieza por la fase 1 y no te detengas hasta entregar el MP4.

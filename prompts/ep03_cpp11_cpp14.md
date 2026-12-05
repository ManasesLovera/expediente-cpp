# Proyecto: Expediente C++ #03 - "El renacimiento: nace el C++ moderno"

Eres director de motion design, guionista e ingeniero. Crea el episodio 3 de mi
playlist "Expediente C++ | Curso en español: de 1979 a C++ moderno":
C++11, C++14 y el nacimiento del C++ moderno.

## Antes de empezar

- Lee `CLAUDE.md`, `PROYECTO.md` y la skill "expediente-cpp".
- Revisa los episodios anteriores (`ep01/`, `ep02/`). Mantén su estilo, voz,
  audio, flujo de punta a punta.
- Trabaja solo en `ep03/`. No modifiques episodios anteriores ni `assets/`
  compartidos sin preguntarme.
- Si falta algo de lo anterior, avísame antes de continuar.

## Entorno

- Ubuntu Desktop 24.04, i7 4ta gen, 16 GB RAM, 1 TB SSD.
- Stack: HyperFrames (animación), ZONOS3-Mini (voz), Python (soundtrack y SFX).
- Revisa qué está instalado antes de instalar algo y pídeme permiso para usar sudo.
- Parte de las herramientas y el kit del episodio más reciente, como indica la
  skill.

## Voz

- ZONOS3-Mini con la voz "Ximena", con la misma instalación, parámetros y
  semilla de los episodios anteriores (están en la skill). No reinstales nada.
- Genera la narración por párrafo, en archivos separados, para poder regenerar
  una sola línea.
- Amplía el diccionario de pronunciación con los términos nuevos (por ejemplo:
  auto, decltype, nullptr, enum class, lambda, rvalue, std::move,
  unique_ptr, shared_ptr, make_unique, constexpr, override, final,
  variadic templates, unordered_map, mutex, future, C++11, C++14) y revisa tú una muestra antes de narrar todo
  (sin esperar mi aprobación).
- Control de la narración: sigue lo que dice la skill sobre ASR. No descargues
  modelos sin mi permiso.

## Formato

- 1920x1080, 30 fps, 16:9, 10 a 12 minutos, MP4 H.264.
- Narración en español latino neutro.
- Guion aprox. 1500 a 1800 palabras.

## Historia

1. Hook (0-15 s): el mismo código en C++03 y en C++11, lado a lado; la
   diferencia se ve antes de explicarla. Sin intro de logo.
2. Por qué C++11 cambió la forma de programar y qué se entiende por "moderno".
3. Escribir menos y decir más: `auto`, `decltype`, range-for, `nullptr`,
   `enum class`, inicialización con llaves.
4. Funciones como valores: lambdas.
5. Mover en vez de copiar: rvalue references y move semantics.
6. Memoria sin `delete`: `unique_ptr` y `shared_ptr`.
7. Más trabajo en compilación y en tipos: `constexpr`, `override` y `final`,
   variadic templates.
8. Biblioteca nueva: `std::array`, `unordered_map`, `thread`, `mutex` y
   `future`.
9. C++14: lambdas genéricas, deducción de retorno, `make_unique`, `constexpr`
   más flexible, literales binarios, variable templates.
10. Cierre: comparación antes (C++03) y después, y gancho al episodio 4.

Para cada novedad: problema, intención, sintaxis, ejemplo y error común.
Usa comparaciones antes/después cuando aclaren el cambio. Agrupa los temas en
escenas según su duración real; no conviertas la lista en slides con bullets.

### Intro en cada cambio de tema

Cada escena después del hook abre con un párrafo propio que anuncia el tema
antes de explicarlo: qué vamos a ver, el nombre completo si es una sigla y qué
problema resuelve (p. ej. "Ahora vamos a ver qué es RAII en C++: Resource
Acquisition Is Initialization. Veremos qué problema resuelve."). En pantalla va
la ficha de capítulo de `build.py` y una pausa antes de la explicación (ver
skill, secciones 1, 3 y 5).

## Rigor

- Verifica cada función y en qué versión apareció en cppreference y fuentes
  primarias (isocpp.org, documentos del comité). Guarda todo en
  `ep03/FUENTES.md` con la tabla afirmación→fuente y lo descartado.
- Si algo no se puede verificar, quítalo. No inventes anécdotas ni citas.
- Escribe los ejemplos en `ep03/code/` y compílalos con `-std=c++11` o
  `-std=c++14` y `-Wall -Wextra -pedantic`. Los "antes" se compilan con
  `-std=c++03`. Guarda la salida de cada uno.
- Comprueba que cada ejemplo de C++14 falla o avisa con `-std=c++11` cuando
  digas que es de C++14.
- Los errores comunes que muestres deben ser reales: compílalos o ejecútalos y
  guarda el mensaje o la salida.
- El código en pantalla debe ser idéntico al archivo compilado.
- Crea `ep03/cheatsheet.md` con el detalle que no quepa en el video.

## Look: collage editorial tipo expediente

- Mismo look de los episodios anteriores y del kit: papel envejecido, recortes
  con borde rasgado, cinta adhesiva, sellos, subrayados con marcador, fichas de
  archivo, grano sutil.
- Colores: papel #EDE3CF, tinta #1B1A17, rojo #C8372D, azul #1F4E79,
  mostaza #E0A526.
- Fuentes locales de `assets/fonts/`: Anton (titulares), Playfair Display
  (citas), Courier Prime (datos y código).
- Profundidad 2.5D: capas con parallax, sombras y cámara que recorre la mesa.
- Las comparaciones antes/después se muestran como dos hojas del expediente
  (la vieja tachada o sellada, la nueva encima), no como dos columnas de slide.
- Evita: gradientes neón, tarjetas genéricas, slides con bullets, emojis.

## Assets

- Reutiliza los assets de `assets/` y de episodios anteriores cuando sirvan.
- Si hace falta algo nuevo: dominio público, CC0 o licencias que permitan este
  uso, en alta resolución, con la licencia verificada en la ficha del archivo.
- Registra autor, URL y licencia en `ep03/CREDITS.md`.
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
tocar archivos fuera de `ep03/`. Al terminar, entrégame directamente el MP4
final. Fases:

1. Investigación + guion completo (aprox. 1500 a 1800 palabras) + ejemplos
   compilados + muestra de voz con el diccionario ampliado.
2. Storyboard escena por escena + 3 frames de estilo renderizados.
3. Muestra de 30 segundos con voz, música y SFX.
4. Episodio completo, construido y revisado escena por escena.
5. QA: lint y check de HyperFrames, extrae frames de cada escena, revisa
   solapes, legibilidad del código, ortografía y sincronía; corrige y renderiza.

## Entregables

MP4 final (`ep03/ep03.mp4`, entregado al terminar), .srt, `FUENTES.md`, `CREDITS.md`, `code/` con los ejemplos y sus
salidas, `cheatsheet.md`, y las lecciones nuevas añadidas a la skill
"expediente-cpp" (edítala al terminar y dime qué cambiaste).

Empieza por la fase 1 y no te detengas hasta entregar el MP4.

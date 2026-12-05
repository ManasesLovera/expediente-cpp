# Proyecto: Expediente C++ #01 - "El problema que lo creó"

Eres director de motion design, guionista e ingeniero. Crea el episodio 1 de mi
playlist "Expediente C++ | Curso en español: de 1979 a C++ moderno".

## Entorno

- Ubuntu Desktop 24.04, i7 4ta gen, 16 GB RAM, 1 TB SSD.
- Stack: HyperFrames (animación), ZONOS3-Mini (voz), Python (soundtrack y SFX).
- Revisa qué está instalado antes de instalar algo y pídeme permiso para usar sudo.

## Voz

- Usa ZONOS3-Mini con la voz femenina en español "Ximena".
- Ya lo probé: localiza esa instalación. Si no la encuentras, pregúntame la
  ruta o cómo lo ejecuté antes de reinstalar.
- Confirma en la documentación oficial los parámetros reales; no los inventes.
- Usa 4 hilos de CPU si es posible.
- Genera la narración por escena, en archivos separados, para poder regenerar
  una sola línea.
- Mantén voz, parámetros y semilla (si existe) iguales en todo el episodio.
- Crea un diccionario de pronunciación (C++, C++20, std::vector, Cfront,
  Simula, Bjarne Stroustrup, CMake) y dame una muestra antes de narrar todo.
- Escucha automática de control: transcribe cada audio y compáralo con el guion
  para detectar palabras omitidas o repetidas.

## Formato

- 1920x1080, 30 fps, 16:9, 5 a 7 minutos, MP4 H.264.
- Narración en español latino neutro.

## Historia

1. Hook (0-15 s): el dilema "velocidad vs organización". Sin intro de logo.
2. El mundo antes: C, y lo que aportaba Simula.
3. Quién es Bjarne Stroustrup, su doctorado y Bell Labs.
4. El problema que intentó resolver.
5. 1979: "C with Classes". Luego el nombre C++ y Cfront.
6. Qué llevó a su adopción: compatibilidad con C, rendimiento, abstracciones.
7. Dónde se usa hoy (solo ejemplos con fuente).
8. Cierre y gancho al episodio 2 (fundamentos y C++98/03).

### Intro en cada cambio de tema

Cada escena después del hook abre con un párrafo propio que anuncia el tema
antes de explicarlo: qué vamos a ver, el nombre completo si es una sigla y qué
problema resuelve (p. ej. "Ahora vamos a ver qué es RAII en C++: Resource
Acquisition Is Initialization. Veremos qué problema resuelve."). En pantalla va
la ficha de capítulo de `build.py` y una pausa antes de la explicación (ver
skill, secciones 1, 3 y 5).

## Rigor

- Verifica cada fecha, nombre, cifra y cita en fuentes primarias
  (stroustrup.com, isocpp.org). Guarda todo en FUENTES.md.
- Si algo no se puede verificar, quítalo. No inventes anécdotas ni citas.
- Incluye 1 o 2 snippets cortos de C vs C++ y compílalos antes de mostrarlos.

## Look: collage editorial tipo expediente

- Papel envejecido, recortes con borde rasgado, cinta adhesiva, sellos,
  subrayados con marcador, fichas de archivo, grano sutil.
- Colores: papel #EDE3CF, tinta #1B1A17, rojo #C8372D, azul #1F4E79,
  mostaza #E0A526.
- Fuentes: Anton (titulares), Playfair Display (citas), Courier Prime
  (datos y código). Descárgalas localmente.
- Profundidad 2.5D: capas con parallax, sombras y una cámara que recorre
  la mesa del expediente.
- Evita: gradientes neón, tarjetas genéricas, slides con bullets, emojis.

## Assets

- Busca en internet, en alta resolución: dominio público, CC0 o licencias que
  permitan este uso. Verifica la licencia en la ficha de cada archivo.
- Registra autor, URL y licencia en CREDITS.md.
- El logo de C++ va sin ninguna alteración.
- Todo local, sin CDN. Si falta una imagen, dibújala o avísame.

## Motion

- Algo nuevo en pantalla cada 3 a 5 segundos.
- Entradas con expo.out, cámara con power2.inOut, salidas con power3.in y
  más cortas que las entradas.
- 3 a 5 tipos de transición, motivados por objetos (hoja que pasa, sello,
  recorte que barre la pantalla).
- El texto que aterriza se queda quieto y dura lo suficiente para leerse.
- Anima con transform y opacity; fija estados iniciales con gsap.set().

## Audio

- La voz manda: genérala primero y sincroniza los beats con su duración real.
- Soundtrack original en Python, tono documental de investigación, que
  evolucione por capítulo.
- SFX propios: papel, sello, máquina de escribir, cinta, whoosh. Varía las tomas.
- Ducking bajo la voz. Mezcla final a -14 LUFS, true peak máximo -1 dBTP.
- Subtítulos en español (.srt) a partir del guion, con tiempos del audio real.

## Proceso: detente en cada checkpoint y espera mi aprobación

1. Investigación + guion completo (aprox. 800 a 950 palabras) + muestra de voz
   con el diccionario de pronunciación.
2. Storyboard escena por escena + 3 frames de estilo renderizados.
3. Muestra de 30 segundos con voz, música y SFX.
4. Episodio completo, construido y revisado escena por escena.
5. QA: lint y check de HyperFrames, extrae frames de cada escena, revisa
   solapes, legibilidad, ortografía y sincronía; corrige y renderiza.

## Entregables

MP4 final, .srt, FUENTES.md, CREDITS.md y una skill "expediente-cpp" con el
estilo, la voz, el audio y el flujo para los siguientes episodios.

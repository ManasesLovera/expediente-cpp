# Expediente C++ — Contexto del proyecto

## Meta final

Playlist pública en YouTube: **"Expediente C++ | Curso en español: de 1979 a C++ moderno"**.

Serie de motion videos que explica C++ desde su origen hasta hoy:

- Creador.
- Problema que resolvió.
- Adopción.
- Sintaxis y novedades por versión (uso, problema e intención).
- Qué es C++ moderno.
- C++20/23 frente a C++17.
- Código moderno.
- Cómo crear apps.
- Frameworks y librerías populares.

## Descripción de la playlist

```text
Abrimos el expediente de C++: quién lo creó, qué problema quería resolver y por
qué se adoptó tanto. Recorremos sus versiones hasta C++ moderno, con sintaxis y
ejemplos, compilación con Makefile y CMake, #include frente a import, y
frameworks y librerías populares. Curso en español, estilo editorial y collage.
```

## Episodios

| # | Tema | Duración estimada |
| --- | --- | --- |
| 1 | Origen y adopción — "El problema que lo creó" | 5-7 min |
| 2 | Fundamentos y C++98/03 | 10-12 min |
| 3 | C++11/14 y el nacimiento del C++ moderno | 10-12 min |
| 4 | C++17 | 7-9 min |
| 5 | C++20 | 10-12 min |
| 6 | C++23, C++26 y comparación con C++17 | 8-10 min |
| 7 | Compilador y herramientas desde la terminal, Makefile vs CMakeLists.txt, proyecto multiarchivo, #include vs import | 12-15 min |
| 8 | Frameworks y librerías por caso de uso | 8-10 min |

Idea: acompañar cada episodio con un repo o cheat sheet con el detalle completo.

## Entorno y stack

- Ubuntu Desktop 24.04, i7 4ta gen, 16 GB RAM, 1 TB SSD.
- HyperFrames.
- ZONOS3-Mini (voz femenina en español "Ximena").
- Soundtrack y SFX en Python.

## Formato y estilo

- 1920x1080, 30 fps, MP4 H.264.
- Español latino neutro, subtítulos `.srt`.
- Collage editorial tipo expediente, 2.5D.
- Paleta:

| Color | Hex |
| --- | --- |
| Papel | `#EDE3CF` |
| Tinta | `#1B1A17` |
| Rojo | `#C8372D` |
| Azul | `#1F4E79` |
| Mostaza | `#E0A526` |

- Fuentes: Anton, Playfair Display, Courier Prime.
- Prohibido: neón, tarjetas genéricas, slides con bullets, emojis.

## Motion y audio

- Algo nuevo cada 3-5 s.
- Entradas `expo.out`, cámara `power2.inOut`, salidas `power3.in` más cortas.
- 3-5 transiciones motivadas por objetos.
- Texto quieto al aterrizar.
- La voz define los tiempos.
- Ducking, -14 LUFS, true peak -1 dBTP.

## Reglas

- Verificar datos en fuentes primarias (`FUENTES.md`).
- Compilar los snippets antes de mostrarlos.
- Assets locales con licencia verificada (`CREDITS.md`).
- Logo de C++ sin alterar.
- Pedir permiso para `sudo`.
- Flujo de punta a punta, sin checkpoints de aprobación: al pedir un episodio se
  entrega directamente el MP4 final. Preguntar solo antes de descargar o instalar
  algo nuevo, usar `sudo` o tocar archivos fuera del episodio.

## Notas técnicas

> [!warning]
> Consultadas en diciembre 2026; reverificar antes de usarlas.

- **C++26:** trabajo técnico completado de nuevo en noviembre 2026 tras fallar la
  primera votación; verificar si ISO ya lo publicó.
- **`import std`:** requiere GCC 15+ o Clang 18.1.2+; Ubuntu anterior a 26.04 trae
  archivos de módulos de libstdc++ rotos. Probar en contenedor o Clang/libc++.

## Estado

- Episodio 1 terminado (voz Ximena).
- Episodio 2 terminado el 2026-12-05: `ep02/ep02.mp4`, 12:37, voz Rodrigo, con intro narrada y ficha de capítulo en cada cambio de tema.
- Episodio 4 terminado el 2026-12-06: `ep04/ep04.mp4`, 9:55, voz Chatterbox Multilingual por defecto (parte en Colab GPU; cómo se hizo en `ep04/colab/README.md`).
- Meta de reutilización: skill `expediente-cpp`.

## Archivos actuales

Inventario observado el 2026-12-05 (solo lectura; el episodio 1 seguía en generación).

- `prompts/` — un prompt por episodio (`ep01`–`ep08`) y `README.md` con el
  orden de uso.
- `.claude/skills/expediente-cpp/SKILL.md` — skill del proyecto.
- `assets/fonts/` — Anton, Courier Prime (Regular, Bold, Italic), Playfair Display
  (normal e itálica, variables) y sus licencias OFL.
- `assets/img/` — fotos e imágenes (Bjarne Stroustrup, Dennis Ritchie, Ken Thompson
  y Dennis Ritchie 1973, Bell Labs Murray Hill, King's College Chapel, Aula de la
  Universidad de Aarhus, Curiosity, logo ISO C) y `_commons.json`.
- `ep01/` — episodio 1:
  - `GUION.md`, `FUENTES.md`, `CREDITS.md`, `PRONUNCIACION.md`, `subtitulos.srt`,
    `muestra_voz.sh`.
  - `snippets/` — `incremento.c`, `pila.c`, `pila.cpp`, `pila_error.cpp`,
    `pila_error.log`.
  - `tools/` — scripts Python/shell: `build.py`, `compara_asr.py`, `dsp.py`,
    `fotos.py`, `mezcla.py`, `narrar.py`, `narrar.sh`, `sfx.py`, `soundtrack.py`,
    `texturas.py`, `tiempos.py`.
  - `voz/` — 8 escenas (`esc01`–`esc08`) divididas en partes con `.txt`,
    `.tts.txt` y `.wav`; `final/` con un `.wav` por escena; `ref/esc01_hook.txt`;
    `duraciones.json`, `silencio.wav`, `server.log`.
  - `audio/` — `cues.json`, `musica.wav`, `mezcla_pre.wav`, `mezcla_master.wav`;
    `sfx/` (campana, carpeta, cinta, hoja, papel, sello, tecleo, whoosh);
    `stems/` (`musica_base`, `musica_duck`, `sfx`, `voz`).
  - `video/` — proyecto HyperFrames: `index.html`, `hyperframes.json`,
    `meta.json`, `timing.json`, `package.json`, `CLAUDE.md`, `AGENTS.md`;
    `src/` (`kit.css`, `kit.js`, `s1`–`s8.html`); `compositions/`
    (`s1`–`s8.html`, `trans.html`); `assets/` (audio, fonts, img, js, tex);
    `renders/` con un render en curso.

# Expediente C++

Fuentes de la serie de motion videos **"Expediente C++ | Curso en español: de 1979 a
C++ moderno"**: quién creó C++, qué problema resolvió, sus versiones hasta C++23/26,
herramientas (Makefile, CMake, `import`) y frameworks populares. Estilo collage
editorial tipo expediente.

Playlist en YouTube (8 episodios):
<https://youtube.com/playlist?list=PLDec35dxaOGE>

## Contenido del repo

| Ruta | Qué contiene |
| --- | --- |
| `PROYECTO.md` | Contexto, episodios, paleta, reglas de estilo y audio |
| `prompts/` | Un prompt por episodio (`ep01`–`ep08`) para Claude Code |
| `.claude/skills/expediente-cpp/` | Skill con el flujo completo de producción |
| `assets/` | Fuentes (OFL) e imágenes con licencia verificada |
| `epNN/GUION.md` | Guion narrado por escenas |
| `epNN/FUENTES.md`, `CREDITS.md` | Fuentes primarias de cada dato y créditos de assets |
| `epNN/snippets/`, `epNN/code/` | Código C/C++ compilado que aparece en pantalla |
| `epNN/tools/` | Scripts de voz, tiempos, audio, composición y mezcla |
| `epNN/video/` | Proyecto HyperFrames (escenas en `src/`, kit CSS/JS) |

Los archivos generados (`*.mp4`, `*.wav`, `renders/`, `.hyperframes/`, binarios) no
se versionan: se regeneran con los pasos de abajo.

## Requisitos

- Python 3 y `ffmpeg`.
- Node.js con HyperFrames (`npx hyperframes`).
- `gcc`/`g++` para compilar los snippets.
- Servidor TTS ZONOS3-Mini local en el puerto 1919 (voces en
  español Ximena o Rodrigo).
- Desde ep04, Chatterbox Multilingual (`chatterbox-tts` 0.1.7) en un venv local o en
  Google Colab con GPU T4: ver [ep04/colab/README.md](ep04/colab/README.md).

## Cómo generar un episodio

Desde la carpeta del proyecto, sustituyendo `epNN` por el episodio:

```bash
bash epNN/code/compila.sh                 # solo si el episodio tiene code/
bash epNN/tools/narrar.sh                 # voz por párrafo con ZONOS3-Mini
python3 epNN/tools/tiempos.py             # pausas, timing.json y subtitulos.srt
python3 epNN/tools/texturas.py            # texturas de papel (primera vez)
python3 epNN/tools/sfx.py && python3 epNN/tools/soundtrack.py
python3 epNN/tools/build.py               # composiciones HyperFrames y cues de SFX
python3 epNN/tools/mezcla.py              # mezcla y master a -14 LUFS
cd epNN/video && npx hyperframes check
npx hyperframes render -o renders/epNN_render.mp4 --quality looks
```

Remux final con el audio master:

```bash
ffmpeg -i renders/epNN_render.mp4 -i ../audio/mezcla_master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart ../epNN.mp4
```

Para un episodio nuevo, abre Claude Code en esta carpeta y pega el prompt de
`prompts/epNN_*.md`; la skill `expediente-cpp` hace el flujo de punta a punta. Los
detalles (voces, motion, mezcla, lecciones aprendidas) están en
`.claude/skills/expediente-cpp/SKILL.md`.

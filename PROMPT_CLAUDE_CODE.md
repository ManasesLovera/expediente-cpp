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

---

## ESTADO ACTUAL (trabajo ya hecho — no lo repitas, continúa desde aquí)

Carpeta del proyecto: `~/Videos/Expediente CPP/`. Guarda TODO ahí (episodio 1 en `ep01/`), incluidos voces, frames y videos. Las fuentes que descargues van en `assets/fonts/` dentro de esa misma carpeta.

### Checkpoint 1 — casi completo
Ya existen en `ep01/`:
- `GUION.md`: guion v1, 8 escenas, 827 palabras (~5,5 min a 150 ppm). Cada dato lleva [F#].
- `FUENTES.md`: F1–F7 (stroustrup.com bio, bs_faq, hopl2.pdf; isocpp.org big-picture; stroustrup.com/applications.html; artículo de Ritchie en el sitio de Bell Labs). Incluye la tabla afirmación→fuente y lo descartado (Dahl/Nygaard no verificados; lista de aplicaciones actualizada en 2021 y sin garantía del autor).
- `PRONUNCIACION.md`: diccionario de 22 términos (sustitución de texto antes del TTS; el guion y el .srt conservan la grafía original).
- `snippets/pila.c` y `snippets/pila.cpp`: compilados con gcc/g++ 13.3 (-Wall -Wextra -pedantic), salida 42. Acceder a `tope` desde fuera de la clase da el error esperado: "'int Pila::tope' is private within this context".
- `muestra_voz.sh`: script de muestra de voz, aún SIN ejecutar.

Falta en el checkpoint 1:
1. Ejecutar la muestra de voz: `bash ~/"Videos/Expediente CPP/ep01/muestra_voz.sh"`. Genera en `ep01/voz/` `muestra_diccionario.wav` y `esc01_hook.wav`. Si falla, lee `ep01/voz/server.log`.
2. Transcribir ambos audios con ASR (revisa `~/AI/ZONOS3-Mini/tools/setup_asr_env.sh` antes de instalar otra cosa) y compararlos con el texto.
3. Presentarme el guion y la muestra, y esperar mi aprobación.

### ZONOS3-Mini — ya localizado (no reinstalar)
- Instalación: `~/AI/ZONOS3-Mini`; binarios en `servers/ggml/build/` (`zonos3-server`, `zonos3-cli`); modelos en `servers/ggml/gguf/` (`backbone-ptq.gguf`, `zac-keep2.gguf`, `spk-encoder.gguf`).
- Voz Ximena: `assets/default_voices/Spanish/Ximena_es_F_1.*`; id del servidor `default_43e790fc116fd62a`.
- Prueba anterior del usuario: `servers/ggml/output/ximena.wav` (8,5 s, 44,1 kHz mono).
- Parámetros confirmados en `servers/ggml/README.md` y `docs/api.md` de esa instalación: POST `/v2/generate` con `language: "es"` (según `model/src/zonos3/registries/languages.json`), `speaker_embedding_id`, `seed` (fija: 1979 para todo el episodio), `stream: false`, `format: "wav"`; el servidor arranca con `--cpu --tts-default-voices-dir ../../assets/default_voices --port 1919`.
- Hilos de CPU: no encontré ninguna opción para esto en README/api.md/guide.md. Revisa `./build/zonos3-server --help` y `./build/zonos3-cli --help`; si no existe, dímelo y no la inventes.

### Pendiente aparte
- Hay una copia duplicada de los archivos en `~/AI/expediente-cpp-01/`. Pregúntame antes de borrarla.

Continúa con el punto 1 de "Falta en el checkpoint 1".

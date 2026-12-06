---
name: expediente-cpp
description: Produce un episodio de la serie "Expediente C++ | Curso en español: de 1979 a C++ moderno" con el mismo estilo (collage editorial tipo expediente), voz (Chatterbox Multilingual, voz por defecto, semilla 1979, local en CPU; antes ZONOS3-Mini), audio (soundtrack y SFX propios en Python, -14 LUFS) y flujo (guion con fuentes → voz → tiempos → composición HyperFrames → mezcla → render → QA). Úsala para crear o regenerar cualquier episodio epNN en ~/Videos/Expediente CPP/.
---

# Expediente C++ — estilo, voz, audio y flujo

El episodio 1 (`ep01/`) es la implementación de referencia. Para un episodio nuevo, copia
`ep01/tools/` y `ep01/video/src/kit.*` a `epNN/` y sigue el flujo de abajo. Todo vive en
`~/Videos/Expediente CPP/`; las fuentes tipográficas están en `assets/fonts/`.

## 1. Rigor y guion

- **Público sin experiencia (feedback del usuario, 2026-12-05).** No asumir background de programación: cada
  término (ownership/dueño, plantilla, header, puntero, hilo…) se explica en palabras cotidianas la primera vez,
  con una analogía concreta ("pair: una cajita con dos compartimentos", "string_view: una ventana que mira sin
  copiar"). Sobreexplicar sin exagerar, sin prisa, sin tono de libro académico. Mejor menos temas bien
  explicados; si el guion se alarga un poco sobre el objetivo por esto, está bien.

- 800–950 palabras (≈ 6–6,8 min tras editar pausas), 8 escenas: hook (0–15 s, sin intro de logo) → contexto → personaje → problema → hito → adopción → hoy (solo ejemplos con fuente) → cierre + gancho al siguiente episodio.
- Cada dato lleva `[F#]` y se verifica en fuentes primarias (stroustrup.com, isocpp.org, documentos originales). Tabla afirmación→fuente y "descartado" en `FUENTES.md`. Si no se puede verificar, se quita.
- Citas: en pantalla, traducción en Playfair + original en inglés en Courier + atribución. Nunca inventar anécdotas.
- Snippets C/C++: escríbelos en `snippets/`, compílalos (`gcc/g++ -Wall -Wextra -pedantic`), guarda la salida, y verifica que el texto en pantalla sea idéntico (el script de verificación compara `<div class="code">` sin etiquetas contra el archivo).
- **Código de ejemplo en inglés (desde ep04).** Todo el código C/C++ va en inglés: identificadores, comentarios, cadenas y salida del programa (p. ej. `limit`, `total`, `// owner moves`, `"closed"`). Solo el código: la narración, los rótulos, las fichas y los subtítulos siguen en español. Al narrar un identificador, dilo tal cual está en el código (y añádelo al diccionario de pronunciación si hace falta). Los nombres de archivo de `code/` también en inglés (`07_lambda.cpp`, `08_capture.cpp`).
- `GUION.md`: `## ESCENA N — Título`, línea de rótulos entre backticks (no se narra) y párrafos narrados. `tools/narrar.py` parsea ese formato.
- **Intro en cada cambio de tema (obligatorio).** Toda escena después del hook abre con un párrafo propio que anuncia el tema antes de explicarlo: qué vamos a ver, el nombre completo si es una sigla y qué problema resuelve. Ejemplo: "Ahora vamos a ver qué es RAII en C++: Resource Acquisition Is Initialization. Veremos qué problema resuelve, y por qué es la base del C++ moderno." Una o dos frases (8–12 s), sin datos nuevos ni `[F#]`; es siempre el párrafo 1 de la escena. Nunca empezar a explicar en la misma frase que aparece el título.

## 2. Voz

**Desde ep04: Chatterbox Multilingual (Resemble AI, MIT), voz por defecto del modelo, local en CPU.** El usuario
la eligió tras una prueba en `test/` (carpeta excluida de git con `.git/info/exclude`).

- Venv: `test/.venv` (Python 3.11, torch 2.6.0+cpu, `chatterbox-tts` 0.1.7; pesos en la caché de Hugging Face).
- `tools/narrar.py` (ep04) carga el modelo una vez y genera **cada oración por separado** (`language_id="es"`,
  `torch.manual_seed(1979)` por oración), recorta el silencio de bordes y une con 0,30 s; un WAV por párrafo
  (`voz/escNN_pMM.wav`). Correr: `HILOS=4 nice -n 19 ../test/.venv/bin/python tools/narrar.py [N | N.P]`.
  torch y chatterbox se importan solo al generar, así `tiempos.py` sigue importando `a_tts`/`escenas` con el
  `python3` del sistema.
- Velocidad real en ep04: ≈ 20–40 × tiempo real en este i7 (la prueba corta daba 9–12 ×; con la RAM llena y el
  swap al 100 % se hunde). Un episodio de ~10 min de voz ≈ 6 h en local: **mejor generarlo en Colab con GPU T4**
  (≈ 10 min). Ver sección 11.
- Revisar siempre el ritmo por oración (caracteres por segundo): Chatterbox a veces alarga una oración corta con
  relleno o ruido (9–10 s para una frase de 3 s). `tools/reparar.py esc08_p01:0 …` regenera solo esas oraciones
  con otras semillas y un tope de tokens, y las empalma en el WAV del párrafo.
- Diccionario: los términos en inglés se escriben "a la española" (`estráctchurd báindings`, `iuník pointer`,
  `no discárd`). Quitar del guion las comas que no son pausa al hablar: Chatterbox frena en cada coma.
- En `CREDITS.md` de cada episodio va la sección **"Voz de la narración"** (voz, modelo, proveedor, ejecución
  local, parámetros). El usuario lo pidió para todos los episodios (ep01–ep03 ya la tienen).

### ZONOS3-Mini (ep01–ep03, referencia)

- Instalación: `~/AI/ZONOS3-Mini/servers/ggml` (binarios `build/zonos3-server`, modelos `gguf/`). No reinstalar.
- Servidor: `./build/zonos3-server gguf/backbone-ptq.gguf --cpu --tts-default-voices-dir ../../assets/default_voices --port 1919`.
- Petición: `POST /v2/generate` con `language: "es"`, `speaker_embedding_id: "default_43e790fc116fd62a"` (Ximena_es_F_1), `seed: 1979`, `stream: false`, `format: "wav"`.
- Voces en español: Ximena (F, `default_43e790fc116fd62a`, ep01) y Rodrigo (M, `default_87250baa043e5bba`, ep02). Se cambia en `VOICE_ID` de `tools/narrar.py`; pregunta cuál usar si el prompt no lo dice.
- Si ya hay un `zonos3-server` escuchando en 1919 (`ss -ltnp | grep 1919`), `narrar.sh` no puede arrancar otro: usa `python3 tools/narrar.py` directamente.
- Hilos: no hay flag `--threads`. El backbone usa `GGML_DEFAULT_N_THREADS = 4`; el decodificador y el encoder leen `ZAC_THREADS=4` y `SPK_THREADS=4` (código fuente: `src/zac.cpp`, `src/spk-encoder.cpp`). `tools/narrar.sh` los exporta.
- `tools/narrar.sh [N | N.P]` genera un WAV por párrafo (`voz/escNN_pMM.wav`) para regenerar una sola línea.
- Diccionario: lista `DICCIONARIO` en `tools/narrar.py` (sustitución antes del TTS; el guion y el `.srt` conservan la grafía). Años y números en palabras (`numero()`). Documentado en `PRONUNCIACION.md`.
- Control: no hay ASR instalado para español (el whisper.cpp de HyperFrames solo trae `small.en`). El usuario revisa a oído; no descargar modelos sin su permiso.

## 3. Tiempos reales y subtítulos

`python3 tools/tiempos.py`:

- Recorta silencios de bordes y limita cada pausa interna a 0,42 s (el TTS deja pausas de 0,6–1,5 s); no cambia velocidad ni tono.
- Alinea cada cláusula (cortes en `, . : ; ? !`) con los silencios reales.
- Escribe `voz/final/escNN.wav` (48 kHz, entrada 1,4 s, cola 1,3 s, escenas redondeadas a frames), `video/timing.json` y `subtitulos.srt` (≤ 2 líneas de 42 caracteres).
- Pausas: 0,75 s entre párrafos; 1,6 s tras la intro de tema (`PAUSA_INTRO`, párrafo 1 de las escenas ≥ 2), para que la cámara viaje de la ficha al contenido sin pisar la voz.

## 4. Look: collage editorial tipo expediente

- Paleta (solo estos): papel `#EDE3CF`, tinta `#1B1A17`, rojo `#C8372D`, azul `#1F4E79`, mostaza `#E0A526`. Mesa oscura con veta sutil.
- Fuentes locales: Anton (titulares, mayúsculas), Playfair Display itálica (citas), Courier Prime (datos, fichas, código).
- Componentes (`video/src/kit.css`): `.paper` (+ `p2`, `p3`, `claro`), `.card` (ficha con renglones azules y línea roja), `.folder` con `.tab` y `.cover`, `.photo` (recorte con pie), `.stamp` (sello con máscara de tinta), `.tape`, `.hl > .mk` (rotulador), `.ul` (subrayado), `svg.draw` (trazos), `.rotulo` (banda inferior con el texto en pantalla), `data-torn="tblr"` (bordes rasgados deterministas).
- Profundidad 2.5D: tres `.layer` con `data-p` (0.6 mesa, 1 plano principal, 1.3 primer plano desenfocado). La cámara (`K.cam`) mueve las capas con parallax.
- Evitar: gradientes neón, tarjetas genéricas, slides con bullets, emojis.
- Créditos de fotos en pantalla (`.credit`, claro sobre la mesa, `data-layout-ignore`). El logo de C++ va en la capa `<!--OVER-->`, sin rotación ni filtros; solo opacidad/escala uniforme.
- **Assets nuevos en cada episodio (libertad del agente).** No te limites a los del ep01: agrega todos los que
  sirvan a la meta (fotos de época, personas, documentos del comité, hardware, logos de proyectos sin alterar,
  capturas propias). Sin pedir permiso, siempre que sean dominio público, CC0 o licencia compatible verificada en
  la ficha (Commons por API), descargados a una carpeta nueva dentro de `epNN/`, revisados antes de usarlos y
  registrados en `CREDITS.md`. Lo único que sigue requiriendo permiso: modelos, paquetes, instalaciones y `sudo`.
- Fotos de terceros: convertir a duotono tinta/papel (máx. 1400 px) y registrar autor, URL, licencia y cambios en `CREDITS.md`. Licencias comprobadas con la API de Commons (`prop=imageinfo&iiprop=extmetadata`).

## 5. Motion (kit `video/src/kit.js`)

- Entradas `expo.out` (`K.drop`, `K.slide`, `K.slam`, `K.pop`, `K.rise`, `K.type`, `K.mark`, `K.line`, `K.draw`, `K.tape`, `K.open`); cámara `power2.inOut` (`K.cam`); salidas `power3.in` y más cortas (`K.out`).
- Algo nuevo cada 3–5 s, anclado a `C[k]` (inicio real de la cláusula k). El texto que aterriza se queda quieto: la cámara solo se mueve entre beats.
- Estados iniciales con `gsap.set` (el kit lo hace en cada entrada) y tweens `fromTo`.
- Transiciones motivadas por objetos (en `tools/build.py`, sub-composición `trans`): **hoja** que pasa, **recorte** que barre con rótulo, **sello** que golpea sobre una hoja, **carpeta** que se cierra y se abre; más los movimientos de cámara por la mesa. Usar 1 primaria + acentos.
- Cada llamada del kit registra su SFX; `build.py` ejecuta la coreografía en Node (modo headless) y escribe `audio/cues.json`.
- **Ficha de capítulo** (`INTRO`, `ficha()` e `intro_js()` en `tools/build.py`): en cada escena con intro, `build.py` añade una carpeta manila arriba en la mesa (cámara en y = −1700) con pestaña tecleada "Expediente N.º NN · Tema k", "Ahora vamos a hablar de", título Anton con subrayado, subtítulo en Playfair itálica, las piezas del tema en Courier y un sello (p. ej. "¿Qué problema resuelve?"), todo anclado a las cláusulas de la intro. Al acabar la intro la cámara baja al contenido y aparece el rótulo. En `timing.json` el párrafo 1 queda fuera de `C`/`CE`: `C[0]` es la primera cláusula del contenido, así que la coreografía de `sN.html` no cambia. La escena debe empezar con la apertura estándar (`K.camSet({ x: 960, y: 540, z: 1.05 })` + `K.cam(tl, 0, …)`), que `build.py` sustituye.

### Formato de una escena (`video/src/sN.html`)

```html
<style>/* estilos de la escena */</style>
<div class="layer" data-p="0.6"><div class="desk"></div>…</div>
<div class="layer" data-p="1">… ids con prefijo sN- …</div>
<div class="layer" data-p="1.3">…</div>
<!--OVER-->
<div class="rotulo" id="sN-rot">…</div>
<script type="text/scene">
  K.camSet({ x: 960, y: 540, z: 1 });
  K.drop(tl, "ficha", C[0]);
</script>
```

## 6. Audio

- `tools/sfx.py`: tomas propias de papel, hoja, sello, tecleo, campana, cinta, whoosh y carpeta (varias semillas; la mezcla rota tomas).
- `tools/soundtrack.py`: re menor, 84 BPM; pad, bajo, arpegio, motivo de piano, latido/tic/bombo según el capítulo (tabla `CAPITULOS`). Lee `timing.json`.
- `tools/mezcla.py`: voz a -16 LUFS, música a -24 LUFS con ducking de -9 dB y carve de -5 dB (1–4 kHz) bajo la voz, SFX con -4 dB bajo la voz. Master con loudnorm en dos pasadas a -14 LUFS / TP -1,5 dBTP (margen para el AAC). Escribe `video/assets/audio/mezcla.wav`, que es la única pista `<audio>` del index.

## 7. Flujo completo

```bash
HILOS=4 nice -n 19 test/.venv/bin/python epNN/tools/narrar.py   # voz Chatterbox por párrafo (≈ 2 h en CPU)
python3 epNN/tools/tiempos.py             # pausas, timing.json, subtitulos.srt
python3 epNN/tools/texturas.py            # solo la primera vez
python3 epNN/tools/sfx.py && python3 epNN/tools/soundtrack.py
python3 epNN/tools/build.py               # compositions/*.html, index.html, cues.json
python3 epNN/tools/mezcla.py              # mezcla y master
cd epNN/video && npx hyperframes check    # debe decir "Check passed"
npx hyperframes snapshot --at <tiempos> --no-end -o <dir>   # revisar cada estación
nice -n 19 npx hyperframes render -o renders/epNN_render.mp4 --quality looks --workers 2   # nunca más de 2 (ver abajo)
```

**Render siempre en modo bajo CPU (obligatorio).** Con `--workers auto` el equipo del usuario se congela; prefiere
esperar más. Usa `nice -n 19` y `--workers 2` en `render` (el usuario lo subió de 1 a 2 en ep04; no más), y `nice -n 19` en `check`, `snapshot`, `narrar.py`,
`soundtrack.py` y `mezcla.py`; corre el render en segundo plano. No subas los workers para ganar tiempo.

Remux final con el master: `ffmpeg -i render.mp4 -i ../audio/mezcla_master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart epNN.mp4`, y verificar con `ebur128=peak=true`.

## 8. Lecciones del episodio 1

- Texto claro (`paper-c`) sobre un papel de fondo se vuelve invisible: no pongas papeles decorativos de las capas 0.6/1.3 bajo texto claro en ninguna posición de cámara.
- Comentarios C `/* */` dentro del HTML disparan `visible_markup_comment`: escribe `&#47;*`.
- No uses `z-index` negativo en el rotulador: usa `mix-blend-mode: multiply` (o `.hl.solid` sobre fondos oscuros).
- Contenido dentro de una carpeta cerrada cuenta como texto solapado: ocúltalo hasta que se abra la tapa.
- El primer frame debe mostrar ya el dilema (sin entrar desde vacío).
- Los rótulos de transición necesitan ≥ 1,3 s legibles.
- Sellos azules sobre la mesa oscura se pierden: ponlos sobre una banda de papel.
- Render en este equipo (i7-4712MQ): ≈ 5 s por segundo de video, ≈ 35 min por episodio.

## 9. Lecciones del episodio 2

- Feedback del usuario tras la primera versión: cambiaba de tema demasiado rápido (título y explicación inmediata). Solución adoptada para toda la serie: intro narrada + ficha de capítulo + pausa en cada cambio de tema (ver secciones 1, 3 y 5).

- Flujo de punta a punta: sin checkpoints; se entrega el MP4 final (preguntar solo ante descargas o `sudo`).
- Código en pantalla generado desde el archivo compilado: en `sN.html` escribe `<div class="code" data-src="x.cpp" data-mark="L:id[:red|blue]" [data-range="a-b"]></div>` y, para salidas reales, `<div class="log" data-log="x.log" data-lines="a-b"></div>`; `build.py` los rellena desde `code/` y `code/salidas/`, y `tools/verifica_codigo.py` confirma que todo es idéntico. Las marcas `data-mark` deben animarse con `K.mark` mientras la cámara está en esa hoja (si no, quedan pintadas desde el inicio).
- `code/compila.sh` compila todo con `-std=c++98 -Wall -Wextra -pedantic` y guarda compilación y ejecución; vuelve a correr `build.py` después (los logs cambian PID y rutas temporales).
- Diccionario de pronunciación con límites de palabra (`(?<![\w+])…(?![\w+])`): `new`, `for`, `map` no tocan palabras españolas y `C++` no toca `C++98`.
- Objetos colocados más allá de x = 1920 dentro de una `.layer` se encogían y partían el texto palabra a palabra (`content_overlap`): el kit ahora fija `width: max-content` en `.layer > .o/.chip/.stamp`.
- Texto de lectura ≥ 28 px (`text_below_floor`): etiquetas de hojas y salidas a 28 px, logs a 27 px.
- `tiempos.py`: el relleno final de escena se calcula con `frames * (SR // 30)` (con `dur * SR` en coma flotante podía salir negativo).
- Una escena por estación de cámara de ~1900 px; cada estación ≈ un párrafo. 10 escenas ≈ 10,5 min con ~1480 palabras (Rodrigo ≈ 140 palabras/min).
- Prueba el build con un `timing.json` provisional (duración por longitud de cláusula) mientras se genera la voz: permite revisar layout y `check` en paralelo.

## 10. Lecciones del episodio 3

- Voz: el ep03 también va con Rodrigo (el usuario lo pidió "igual que ep02"). Si el prompt dice otra voz, pregunta.
- Si ya hay un `zonos3-server` en 1919, úsalo y bájale la prioridad (`renice -n 19 -p <pid>`); narra con `nice -n 19 python3 tools/narrar.py` en segundo plano (≈ 15 min para ~1450 palabras).
- `narrar.py` lee el guion **al arrancar**: si corriges el guion mientras narra, regenera después ese párrafo (`narrar.py 9.4`).
- `numero()` ahora cubre 2000–2099 ("dos mil once"). Diccionario ampliado con `nullptr`, `constexpr`, `unique_ptr`, `std::move`, etc. (ver `ep03/PRONUNCIACION.md`).
- Control de duración sin ASR: palabras por minuto por párrafo (110–170 es normal; los párrafos con muchas siglas como "C++14" bajan a ~100 porque una "palabra" son cuatro sílabas habladas).
- `code/compila.sh` elige el estándar por archivo (`std_de`) y genera también los logs "cruzados": lo de C++11 compilado como C++03 y lo de C++14 como C++11. Revisa esos logs antes de narrar qué falla y qué solo avisa (el separador de dígitos en C++11 da aviso **y** error).
- `.layer > .o` fuerza `width: max-content`: un ancho puesto en el `<style>` de la escena pierde; pon el ancho **en línea** (`style="width:520px"`) en fichas con texto que debe partirse.
- Una hoja de código estrecha con líneas largas se desborda y asoma en la estación vecina: ancho de hoja ≥ (caracteres × 16,8 px a 28 px) + 88 px.
- Tamaños mínimos de la serie desde ep03: `.code.sm` 28/39 px, `.log` 28/36 px, `.meta` 28 px (elimina casi todos los `text_below_floor`).
- `tiempos.py` tiene `COLA_ESC` por escena: la escena 1 (carpeta de título) y la 10 (despedida) necesitan ~4 s de cola para que el título se lea.
- Sello de la ficha de capítulo en `left:860px` (en 1060 se salía de la carpeta).
- Antes/después "como hojas del expediente": hoja vieja a la izquierda con tachón SVG y sello, hoja nueva encima a la derecha solapando solo el margen (sin tapar código, sin `content_overlap`).
- Render con poca CPU **siempre** (pedido del usuario: la PC se congelaba con varios workers y prefiere esperar): `nice -n 19 npx hyperframes render --workers 1`; check, snapshots, voz y audio también con `nice -n 19`. Ver sección 7.

## 11. Lecciones del episodio 4

- Voz con Chatterbox: en local tardaba ~38 s por segundo de audio (RAM llena, swap al 100 %). Se generaron 18
  párrafos en Google Colab (GPU T4, gratis) con `narrar_colab.ipynb` + `colab_ep04.zip`: los `.tts.txt` ya pasados
  por el diccionario y un script con el mismo código de `narrar.py` y `device="cuda"`. El usuario sube el zip,
  ejecuta todo y descarga `voz_ep04.zip` (queda en `~/Downloads`). Excluir esos zips de git.
- En Colab: `pip install chatterbox-tts==0.1.7` deja un `torchvision` incompatible con torch 2.6 y la importación
  falla (`operator torchvision::nms does not exist`): el notebook debe hacer `pip uninstall -y torchvision`.
  Generar en un proceso aparte (`!python script.py`) evita reiniciar el kernel tras instalar.
- Fijar la revisión de Hugging Face con `snapshot_download(revision=…)` + `from_local` (`from_pretrained` usa `main`).
- Párrafos de CPU y de GPU no son idénticos con la misma semilla, pero el cambio cae en el límite de párrafo y no se
  nota. `narrar.py --unir` une WAV ya existentes sin regenerar.
- 13 de 26 párrafos tenían alguna oración estirada (relleno o ruido final). Detección sin ASR: las pausas de 0,30 s
  entre oraciones son ceros exactos, así se separa cada oración y se mide caracteres/s (normal 14–20; < 9 es
  sospechoso). `tools/reparar.py` las regenera con semillas 1980–1984 y `max_new_tokens` limitado a ~1,8 × la
  duración esperada, para que un intento que divaga se corte pronto.
- La CPU quedó clavada en ~320 MHz (por debajo del mínimo de 800 MHz, con avisos térmicos de `amdgpu` en el log):
  limitación de hardware, no se arregla sin `sudo`; reiniciar la devolvió a ~3 GHz. Si todo va 10 × más lento,
  mirar `grep MHz /proc/cpuinfo` antes de esperar.
- `content_overlap` falso al deslizar una hoja inclinada (`K.slide` con `rot`): con `rot: 0` desaparece.
- Duración final con público principiante: 9:55 para ~1650 palabras (por encima de los 7–9 min previstos).

# CREDITS — Expediente C++ #03 "El renacimiento: nace el C++ moderno"

Mismos assets verificados en los episodios 1 y 2 (licencias comprobadas en la ficha de Wikimedia Commons con la
API `imageinfo/extmetadata` el 2026-12-05; metadatos en `../assets/img/_commons.json`). No se añadieron imágenes
nuevas: los archivos de `video/assets/img/` son copias byte a byte de los del ep02 (`cmp` verificado).

## Imágenes

| Uso en el video | Archivo original | Autor | Licencia | Ficha |
| --- | --- | --- | --- | --- |
| Logo de C++ (escenas 1 y 10), **sin alterar** | ISO C++ Logo.svg | Jeremy Kratz | Dominio público | <https://commons.wikimedia.org/wiki/File:ISO_C%2B%2B_Logo.svg> |
| Foto de Bjarne Stroustrup (escena 2) | Bjarne-stroustrup.jpg | Julia Kryuchkova | CC BY-SA 2.5 | <https://commons.wikimedia.org/wiki/File:Bjarne-stroustrup.jpg> |

### Cambios realizados (requerido por CC BY-SA)

- La foto de Stroustrup es la versión del episodio 1: duotono tinta `#1B1A17` / papel `#EDE3CF`, máximo 1400 px
  (`ep01/tools/fotos.py`). La versión modificada se comparte bajo CC BY-SA 2.5, como el original.
- El crédito de la foto aparece en pantalla junto a la imagen.
- El logo de C++ es el archivo original, sin filtros, rotación ni recoloreado (solo opacidad y escala uniforme).

## Cita

- Escena 2: primera parte de una frase del "C++11 FAQ" de Bjarne Stroustrup
  (<https://www.stroustrup.com/C++11FAQ.html>), en inglés con traducción propia (cita breve con atribución).

## Tipografías (github.com/google/fonts, licencia SIL Open Font License 1.1)

| Fuente | Uso | Licencia |
| --- | --- | --- |
| Anton | titulares | OFL 1.1 (`../assets/fonts/OFL-anton.txt`) |
| Playfair Display | citas | OFL 1.1 (`../assets/fonts/OFL-playfairdisplay.txt`) |
| Courier Prime | datos y código | OFL 1.1 (`../assets/fonts/OFL-courierprime.txt`) |

## Creación propia (sin terceros)

- Texturas de papel, manila, mesa, grano, café y tinta: generadas por `ep01/tools/texturas.py` (copiadas).
- Soundtrack original: `tools/soundtrack.py` (misma base de la serie; tabla `CAPITULOS` nueva para el ep03).
- Efectos de sonido: tomas de `ep01/tools/sfx.py` (copiadas; la mezcla rota tomas).
- Voz: ZONOS3-Mini (instalación local), voz por defecto **"Rodrigo"** (`Rodrigo_es_M_1`), semilla 1979.
- Código y salidas del compilador: `code/` (GCC 15.2.0).
- GSAP (`video/assets/js/gsap.min.js`), copia local del ep02.

## Voz de la narración

| Campo | Valor |
| --- | --- |
| Voz | Rodrigo (`Rodrigo_es_M_1 · default_87250baa043e5bba`), voz por defecto del modelo |
| Modelo | ZONOS3-Mini, backbone `backbone-ptq.gguf` (cuantizado) + `zac-keep2.gguf` + `spk-encoder.gguf` |
| Proveedor | Zyphra (<https://huggingface.co/Zyphra/ZONOS3-Mini>), licencia MIT |
| Ejecución | Local, solo CPU: servidor C++/ggml `zonos3-server` en `~/AI/ZONOS3-Mini/servers/ggml` (commit `a50e141`, 2026-11-17), puerto 1919 |
| Parámetros | `language: "es"`, `seed: 1979`, un WAV por párrafo (`tools/narrar.py`) |
| Servicios en la nube | Ninguno |

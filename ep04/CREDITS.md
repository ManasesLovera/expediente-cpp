# CREDITS — Expediente C++ #04 "C++17: menos ceremonia"

Licencias comprobadas en la ficha de Wikimedia Commons con la API `imageinfo/extmetadata` el 2026-12-05;
metadatos guardados en `img_src/*.json`.

## Imágenes

| Uso en el video | Archivo original | Autor | Licencia | Ficha |
| --- | --- | --- | --- | --- |
| Logo de C++ (escenas 1 y 8), **sin alterar** | ISO C++ Logo.svg | Jeremy Kratz | Dominio público | <https://commons.wikimedia.org/wiki/File:ISO_C%2B%2B_Logo.svg> |
| Fichero de madera (escena 6, `filesystem`) — **nuevo** | Wooden Card Catalog Furniture.jpg | MarkBuckawicki | CC0 1.0 | <https://commons.wikimedia.org/wiki/File:Wooden_Card_Catalog_Furniture.jpg> |
| Cajón de fichas (escena 6, listado de archivos) — **nuevo** | Copyright Card Catalog Drawer.jpg | Michael Holley (Swtpc6800) | Dominio público (cedida por el autor) | <https://commons.wikimedia.org/wiki/File:Copyright_Card_Catalog_Drawer.jpg> |

### Cambios realizados

- Las dos fotos nuevas se convirtieron a duotono tinta `#1B1A17` / papel `#EDE3CF`, máximo 1400 px
  (`tools/fotos.py`). Originales en `img_src/`.
- El crédito de cada foto aparece en pantalla junto a la imagen.
- El logo de C++ es el archivo original (`cmp` idéntico al de `assets/img/ISO_C_Logo.svg`), sin filtros,
  rotación ni recoloreado (solo opacidad y escala uniforme).

## Tipografías (github.com/google/fonts, licencia SIL Open Font License 1.1)

| Fuente | Uso | Licencia |
| --- | --- | --- |
| Anton | titulares | OFL 1.1 (`../assets/fonts/OFL-anton.txt`) |
| Playfair Display | citas y subtítulos | OFL 1.1 (`../assets/fonts/OFL-playfairdisplay.txt`) |
| Courier Prime | datos, fichas y código | OFL 1.1 (`../assets/fonts/OFL-courierprime.txt`) |

## Creación propia (sin terceros)

- Texturas de papel, cartulina manila, mesa, grano, mancha de café y máscara de tinta: `tools/texturas.py`
  (copiadas del episodio 3).
- Soundtrack original: `tools/soundtrack.py` (8 capítulos).
- Efectos de sonido: `tools/sfx.py` (tomas del episodio 3).
- Ejemplos de código y sus salidas: `code/`, compilados con GCC 15.2.0.
- Animación y composición: HyperFrames 0.10.15 + GSAP (copia local).

## Voz de la narración

| Campo | Valor |
| --- | --- |
| Voz | Voz por defecto del modelo (`conds.pt` incluido en los pesos), sin clonar ninguna voz real |
| Modelo | Chatterbox Multilingual (`t3_mtl23ls_v2.safetensors`, `s3gen.pt`, `ve.pt`), paquete `chatterbox-tts` 0.1.7, idioma `es` |
| Proveedor | Resemble AI (<https://github.com/resemble-ai/chatterbox>, pesos en <https://huggingface.co/ResembleAI/chatterbox>, revisión `5bb1f6ee`), licencia MIT |
| Ejecución | Mixta. Local en CPU (torch 2.6.0+cpu, Python 3.11, venv `../test/.venv`, `nice -n 19`, 4 hilos): 8 párrafos (esc01_p01, esc02_p01–p04, esc03_p02–p03, esc04_p01). Google Colab con GPU NVIDIA T4 (mismo paquete y revisión, `device="cuda"`, Python 3.13): los otros 18 párrafos |
| Reparación | 13 oraciones que el modelo alargó con relleno o ruido se regeneraron en local con semillas 1980–1984 y un tope de tokens, eligiendo la de ritmo normal (`tools/reparar.py`, registro en `voz/reparar.log`) |
| Parámetros | Semilla 1979 por oración (1980–1984 en las oraciones reparadas), `exaggeration` 0.5, `cfg_weight` 0.5, `temperature` 0.8 (valores por defecto); una oración por llamada, silencios de borde recortados, 0,30 s entre oraciones (`tools/narrar.py`) |
| Marca de agua | Chatterbox añade una marca de agua inaudible (Perth) a todo audio generado |
| Servicios en la nube | Google Colab (GPU T4) para 18 párrafos, porque en local el equipo iba a ~38 s por segundo de audio; descarga de pesos desde Hugging Face |

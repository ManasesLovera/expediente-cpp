# CREDITS — Expediente C++ #01 "El problema que lo creó"

Licencias verificadas en la ficha de cada archivo (Wikimedia Commons, API `imageinfo/extmetadata`) el 2026-12-05.
Metadatos completos en `../assets/img/_commons.json`.

## Imágenes

| Uso en el video | Archivo original | Autor | Licencia | Ficha |
| --- | --- | --- | --- | --- |
| Logo de C++ (escenas 1 y 8), **sin alterar** | ISO C++ Logo.svg | Jeremy Kratz | Dominio público | <https://commons.wikimedia.org/wiki/File:ISO_C%2B%2B_Logo.svg> |
| Foto de Bjarne Stroustrup (escena 3) | Bjarne-stroustrup.jpg | Julia Kryuchkova | CC BY-SA 2.5 | <https://commons.wikimedia.org/wiki/File:Bjarne-stroustrup.jpg> |
| Foto de Dennis Ritchie (escena 2) | Dennis Ritchie 2011.jpg | Denise Panyik-Dale | CC BY 2.0 | <https://commons.wikimedia.org/wiki/File:Dennis_Ritchie_2011.jpg> |
| Ken Thompson y Dennis Ritchie, 1973 (escena 2) | Ken Thompson and Dennis Ritchie--1973.jpg | Autor desconocido | Dominio público | <https://commons.wikimedia.org/wiki/File:Ken_Thompson_and_Dennis_Ritchie--1973.jpg> |
| Bell Telephone Laboratories, Murray Hill (escena 3) | Bell Telephone Laboratories, Murray Hill, New Jersey. LOC gsc.5a08397.jpg | Gottscho-Schleisner Collection (Library of Congress) | Dominio público | <https://commons.wikimedia.org/wiki/File:Bell_Telephone_Laboratories,_Murray_Hill,_New_Jersey._LOC_gsc.5a08397.jpg> |
| Universidad de Aarhus (escena 3) | Aula Aarhus University seen from the university park in light snow Aarhus Denmark 2021.jpg | Ciara Ní Riain | CC BY 4.0 | <https://commons.wikimedia.org/wiki/File:Aula_Aarhus_University_seen_from_the_university_park_in_light_snow_Aarhus_Denmark_2021.jpg> |
| Cambridge, Inglaterra (escena 3) | 20130808 Kings College Chapel 01.jpg | Dmitry Tonkonog | CC BY-SA 3.0 | <https://commons.wikimedia.org/wiki/File:20130808_Kings_College_Chapel_01.jpg> |
| Rover Curiosity, imagen ilustrativa (escena 7) | Curiosity - Robot Geologist and Chemist in One!.jpg | NASA/JPL-Caltech | Dominio público | <https://commons.wikimedia.org/wiki/File:Curiosity_-_Robot_Geologist_and_Chemist_in_One!.jpg> |

### Cambios realizados (requerido por CC BY / CC BY-SA)

- Todas las fotos (no el logo) se convirtieron a duotono tinta `#1B1A17` / papel `#EDE3CF`, se redujeron a un máximo de 1400 px y se recortaron visualmente como "recortes de expediente".
  Script: `ep01/tools/fotos.py`.
- Las versiones modificadas de las fotos CC BY-SA 2.5 y CC BY-SA 3.0 se comparten bajo la misma licencia que su original.
- El crédito de cada foto aparece en pantalla junto a la imagen.
- El logo de C++ se usa byte a byte igual al archivo original (`cmp` verificado), sin filtros, rotación ni recoloreado.
- El libro de la escena 5 es una ilustración dibujada (no reproduce la portada real) y así se indica en pantalla.

## Tipografías (descargadas de github.com/google/fonts, licencia SIL Open Font License 1.1)

| Fuente | Uso | Licencia |
| --- | --- | --- |
| Anton | titulares | OFL 1.1 (`assets/fonts/OFL-anton.txt`) |
| Playfair Display | citas | OFL 1.1 (`assets/fonts/OFL-playfairdisplay.txt`) |
| Courier Prime | datos y código | OFL 1.1 (`assets/fonts/OFL-courierprime.txt`) |

## Creación propia (sin terceros)

- Texturas de papel, cartulina manila, mesa, grano, mancha de café y máscara de tinta: `ep01/tools/texturas.py`.
- Soundtrack original: `ep01/tools/soundtrack.py`.
- Efectos de sonido (papel, hoja, sello, máquina de escribir, cinta, whoosh, carpeta): `ep01/tools/sfx.py`.
- Voz: ZONOS3-Mini (instalación local), voz por defecto "Ximena" (`Ximena_es_F_1`), semilla 1979.
- Animación y composición: HyperFrames 0.10.15 + GSAP 3.15.0 (copia local incluida en el paquete de HyperFrames).

## Voz de la narración

| Campo | Valor |
| --- | --- |
| Voz | Ximena (`Ximena_es_F_1 · default_43e790fc116fd62a`), voz por defecto del modelo |
| Modelo | ZONOS3-Mini, backbone `backbone-ptq.gguf` (cuantizado) + `zac-keep2.gguf` + `spk-encoder.gguf` |
| Proveedor | Zyphra (<https://huggingface.co/Zyphra/ZONOS3-Mini>), licencia MIT |
| Ejecución | Local, solo CPU: servidor C++/ggml `zonos3-server` en `~/AI/ZONOS3-Mini/servers/ggml` (commit `a50e141`, 2026-11-17), puerto 1919 |
| Parámetros | `language: "es"`, `seed: 1979`, un WAV por párrafo (`tools/narrar.py`) |
| Servicios en la nube | Ninguno |

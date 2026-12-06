# Ep04: narración con Chatterbox en Google Colab (GPU T4)

Cómo se generó la voz del episodio 4 ("C++17, menos ceremonia"): qué modelo se usó,
por qué se movió a Colab, cuánto tiempo se ahorró y qué hizo cada parte (el agente
y la persona). Sirve de receta para los próximos episodios.

## Modelo y voz

| Campo | Valor |
| --- | --- |
| Modelo | Chatterbox Multilingual (Resemble AI, licencia MIT), paquete `chatterbox-tts` 0.1.7 |
| Pesos | `ResembleAI/chatterbox` en Hugging Face, revisión fija `5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18` |
| Voz | La voz por defecto del modelo (`conds.pt`, la prueba `a_default`), sin clonar a nadie |
| Idioma | `language_id="es"` |
| Parámetros | Semilla 1979 por oración, `exaggeration` 0.5, `cfg_weight` 0.5, `temperature` 0.8 |
| Generación | Una oración por llamada, silencios de borde recortados, 0,30 s entre oraciones |
| Resultado | 26 párrafos, 563,3 s de voz (el video final dura 9:55) |

El detalle de licencias y procedencia está en [../CREDITS.md](../CREDITS.md).

## Por qué Colab

En local (i7-4712MQ de 4 núcleos, 16 GB de RAM, sin GPU NVIDIA) el modelo corre en CPU:

- En la prueba inicial iba a ~9 s de cálculo por segundo de audio.
- Con el episodio completo la RAM se llenó (el modelo ocupa ~5,3 GB y la swap
  quedó al 100 %) y bajó a **~32–38 s por segundo de audio**.
- En 2 h 15 min (17:56–20:11 del 2026-12-05) solo terminó 9 de 26 párrafos
  (253 s de audio). Al ritmo medido, el episodio completo habría tardado
  **~5–6 horas** solo en la voz.

En Colab, con una GPU NVIDIA T4 del plan gratuito, el mismo código genera mucho
más rápido.

## Tiempo ahorrado

| Tramo | Local (CPU) | Colab (GPU T4) |
| --- | --- | --- |
| 18 párrafos usados de Colab (334 s de audio) | ~3–3,5 h (estimado al ritmo medido) | ~10–14 min, incluida la instalación |
| Episodio completo (563 s de audio) | ~5–6 h (estimado) | ~2 h 30 min en la práctica: el local corrió mientras se preparaba Colab |

**Ahorro: unas 3 horas** en la generación de voz. El tiempo de Colab va desde que
se arregló la instalación (20:07) hasta que llegó `voz_ep04.zip` (20:20).

Al final se usaron 8 párrafos locales (esc01_p01, esc02_p01–p04, esc03_p02–p03,
esc04_p01) y 18 de Colab. Con la misma semilla, CPU y GPU no dan audio idéntico,
pero el cambio cae en el límite entre párrafos y no se nota.

## Archivos

| Archivo | En git | Qué es |
| --- | --- | --- |
| [narrar_colab.ipynb](narrar_colab.ipynb) | Sí | Notebook de 5 celdas: GPU, subir zip, instalar, generar, descargar |
| [narrar_colab.py](narrar_colab.py) | Sí | Script de generación: el mismo código que `tools/narrar.py` con `device="cuda"` |
| `../colab_ep04.zip` | No | Paquete que se sube a Colab: `ep04_colab/narrar_colab.py` + `ep04_colab/textos/*.tts.txt` |
| `../voz_ep04.zip` | No | Lo que devuelve Colab: `wav/escNN_pMM.wav` |
| `../reparar_colab.ipynb`, `../reparar_ep04.zip` | No | Paquete para reparar oraciones en Colab; se preparó pero no se usó |

Los zips se excluyen en `.git/info/exclude` porque son derivados y pesados.

## Workflow del agente (Claude Code)

1. **Textos listos para el TTS.** `tools/narrar.py` parte el guion en párrafos y
   escribe `voz/escNN_pMM.tts.txt` con el diccionario de pronunciación ya aplicado
   (términos en inglés escritos como se pronuncian, como "estráctchurd báindings", y años y números en palabras). Así Colab no
   necesita el guion ni el diccionario.
2. **Script para GPU.** `narrar_colab.py` copia la lógica de `narrar.py`: misma
   revisión fija del modelo (`snapshot_download(revision=…)` + `from_local`, porque
   `from_pretrained` siempre baja `main`), misma semilla, mismo recorte y pausas.
   Solo cambia `device="cuda"`. Salta los WAV que ya existen, así que se puede
   volver a correr si Colab se desconecta.
3. **Zip solo con lo que falta.** Se empaquetan los `.tts.txt` de los párrafos que
   todavía no tienen WAV local, más el script:

   ```bash
   cd ep04
   rm -rf /tmp/ep04_colab && mkdir -p /tmp/ep04_colab/textos
   cp colab/narrar_colab.py /tmp/ep04_colab/
   for t in voz/esc*_p*.tts.txt; do
     [ -f "${t%.tts.txt}.wav" ] || cp "$t" /tmp/ep04_colab/textos/
   done
   (cd /tmp && zip -q -r - ep04_colab) > colab_ep04.zip
   cp colab/narrar_colab.ipynb .
   ```

4. **Notebook.** `narrar_colab.ipynb` comprueba la GPU, pide el zip, instala
   `chatterbox-tts==0.1.7`, quita `torchvision` (ver abajo), genera en un proceso
   aparte (`!python narrar_colab.py`, para no reiniciar el kernel tras instalar)
   y descarga `voz_ep04.zip`.
5. **Mientras tanto,** la narración local sigue corriendo como respaldo. Cuando
   llega el zip se detiene y se libera la RAM.
6. **Al volver el zip:** se descomprime `wav/` en `ep04/voz/`, se elige por
   párrafo la versión local o la de Colab, y se unen las escenas sin regenerar:

   ```bash
   cd ep04
   unzip -o -j voz_ep04.zip 'wav/*' -d voz/
   ../test/.venv/bin/python tools/narrar.py --unir
   ```

7. **Control de calidad sin ASR.** Las pausas de 0,30 s entre oraciones son ceros
   exactos, así que se puede separar cada oración y medir caracteres por segundo
   (lo normal es 14–20; menos de 9 es sospechoso). Colab devolvió 13 oraciones
   estiradas (relleno o murmullo al final). `tools/reparar.py` las regeneró en
   local con semillas 1980–1984 y un tope de tokens, y las reinsertó en su
   párrafo (originales en `voz/respaldo/`, registro en `voz/reparar.log`).
8. **Resto del flujo en local:** `tiempos.py`, `sfx.py`, `soundtrack.py`,
   `build.py`, `mezcla.py`, `hyperframes check`, render y remux.

## Workflow de la persona

1. Abrir <https://colab.research.google.com> con una cuenta de Google.
2. **Archivo → Subir cuaderno** y elegir `ep04/narrar_colab.ipynb`.
3. **Entorno de ejecución → Cambiar tipo de entorno de ejecución → GPU T4 →
   Guardar.** El plan gratuito alcanza.
4. **Entorno de ejecución → Ejecutar todas.** Si Colab avisa que el cuaderno no
   es de Google, pulsar **Ejecutar de todos modos**.
5. Cuando la celda 2 muestre **Elegir archivos**, seleccionar `ep04/colab_ep04.zip`.
6. Esperar: la instalación tarda ~3 min y la generación ~8–10 min. La celda 4
   imprime una línea por párrafo (`[3/21] OK esc03_p03.wav 27.10s en 25s`) y
   termina con `LISTO`.
7. El navegador descarga `voz_ep04.zip` en `~/Downloads`. Moverlo a la carpeta
   `ep04/` del proyecto (en el ep04 el agente lo encontró también en `~/Downloads`).
8. Avisar al agente ("done"). Desde ahí todo sigue en local, sin más pasos manuales.

Si una celda muestra un error en rojo, copiarlo en el chat. Los avisos de
dependencias de pip (starlette, google-adk) se pueden ignorar.

## Problemas encontrados

- **`operator torchvision::nms does not exist`.** `chatterbox-tts` 0.1.7 instala
  torch 2.6, y el `torchvision` que trae Colab exige otro torch, así que la
  importación falla. Arreglo: `!pip uninstall -y torchvision` después de instalar
  (ya incluido en la celda 3 del notebook de esta carpeta).
- **Oraciones estiradas.** Ver el paso 7 del agente. Revisar siempre el ritmo por
  oración antes de seguir con tiempos y mezcla.
- **La reparación local fue lenta** (varias horas para 13 oraciones) porque cada intento
  que divaga puede generar hasta 40 s de audio y la CPU quedó limitada a ~320 MHz
  por temperatura. En el próximo episodio conviene reparar también en Colab.

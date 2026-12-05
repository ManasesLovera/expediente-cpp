#!/usr/bin/env python3
"""Fotos de terceros -> duotono tinta/papel (máx. 1400 px) para el look de expediente.
Entrada: ep04/img_src (originales de Commons, licencia en los .json). Salida: video/assets/img.
El logo de C++ se copia sin cambios desde assets/."""
import shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageOps

EP = Path(__file__).resolve().parent.parent
SRC, DST = EP / "img_src", EP / "video" / "assets" / "img"
INK, PAP = np.array([0x1B, 0x1A, 0x17], float), np.array([0xED, 0xE3, 0xCF], float)
JOBS = {"Wooden Card Catalog Furniture.jpg": "fichero.jpg",
        "Copyright Card Catalog Drawer.jpg": "cajon_fichas.jpg"}

DST.mkdir(parents=True, exist_ok=True)
for a, b in JOBS.items():
    im = Image.open(SRC / a).convert("L")
    im.thumbnail((1400, 1400))
    im = ImageEnhance.Contrast(ImageOps.autocontrast(im, cutoff=1)).enhance(1.12)
    g = np.asarray(im, float)[..., None] / 255
    Image.fromarray((INK * (1 - g) + PAP * g).astype(np.uint8)).save(DST / b, quality=90)
shutil.copyfile(EP.parent / "assets" / "img" / "ISO_C_Logo.svg", DST / "cpp_logo.svg")  # logo sin alterar
print("ok")

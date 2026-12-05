#!/usr/bin/env python3
"""Fotos de terceros -> duotono tinta/papel (máx. 1400 px) para el look de expediente.
Entrada: ../assets/img (originales de Commons). Salida: video/assets/img. El logo se copia sin cambios."""
import shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageOps

RAIZ = Path(__file__).resolve().parents[2]
SRC, DST = RAIZ / "assets" / "img", RAIZ / "ep01" / "video" / "assets" / "img"
INK, PAP = np.array([0x1B, 0x1A, 0x17], float), np.array([0xED, 0xE3, 0xCF], float)
JOBS = {"Bjarne_stroustrup.jpg": "stroustrup.jpg", "Dennis_Ritchie_2011.jpg": "ritchie.jpg",
        "Bell_Telephone_Laboratories_Murray_Hill_New_Jersey.jpg": "bell_labs.jpg",
        "20130808_Kings_College_Chapel_01.jpg": "cambridge.jpg",
        "Aula_Aarhus_University_seen_from_the_university_pa.jpg": "aarhus.jpg",
        "Curiosity_Robot_Geologist_and_Chemist_in_One.jpg": "rover.jpg",
        "Ken_Thompson_and_Dennis_Ritchie_1973.jpg": "thompson_ritchie_1973.jpg"}

DST.mkdir(parents=True, exist_ok=True)
for a, b in JOBS.items():
    im = Image.open(SRC / a).convert("L")
    im.thumbnail((1400, 1400))
    im = ImageEnhance.Contrast(ImageOps.autocontrast(im, cutoff=1)).enhance(1.12)
    g = np.asarray(im, float)[..., None] / 255
    Image.fromarray((INK * (1 - g) + PAP * g).astype(np.uint8)).save(DST / b, quality=90)
shutil.copyfile(SRC / "ISO_C_Logo.svg", DST / "cpp_logo.svg")  # logo sin alterar
print("ok")

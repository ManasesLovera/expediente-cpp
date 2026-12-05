#!/usr/bin/env python3
"""Texturas dibujadas para el look 'expediente' (sin assets de terceros).
Salida: ep02/video/assets/tex/*.png"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "video" / "assets" / "tex"
PAPEL = np.array([0xED, 0xE3, 0xCF], float)
TINTA = np.array([0x1B, 0x1A, 0x17], float)
MOSTAZA = np.array([0xE0, 0xA5, 0x26], float)


def ruido_suave(h, w, escala, seed, octavas=4):
    r = np.random.default_rng(seed)
    acc = np.zeros((h, w))
    amp, tot = 1.0, 0.0
    for o in range(octavas):
        s = max(2, int(escala / 2 ** o))
        small = r.standard_normal((h // s + 2, w // s + 2))
        img = Image.fromarray(((small - small.min()) / np.ptp(small) * 255).astype(np.uint8))
        img = img.resize((w + 2 * s, h + 2 * s), Image.BICUBIC).crop((s, s, s + w, s + h))
        acc += (np.asarray(img, float) / 255 - 0.5) * amp
        tot += amp
        amp *= 0.5
    return acc / tot


def fibras(h, w, seed, n=2500):
    r = np.random.default_rng(seed)
    img = Image.new("L", (w, h), 0)
    px = img.load()
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(0, h)
        ang = r.uniform(0, np.pi)
        L = r.integers(6, 30)
        v = int(r.uniform(20, 70))
        for k in range(L):
            xx, yy = int(x + np.cos(ang) * k) % w, int(y + np.sin(ang) * k) % h
            px[xx, yy] = max(px[xx, yy], v)
    return np.asarray(img.filter(ImageFilter.GaussianBlur(0.6)), float) / 255


def papel(w, h, seed, envejecido=0.6, base=PAPEL):
    n1 = ruido_suave(h, w, 220, seed)
    n2 = ruido_suave(h, w, 18, seed + 1, 2)
    fib = fibras(h, w, seed + 2, int(w * h / 900))
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy]) / (0.18 * min(w, h))
    borde = np.clip(1 - d, 0, 1) ** 2
    manchas = np.clip(ruido_suave(h, w, 300, seed + 3) * 3 - 0.6, 0, 1)
    rgb = base[None, None, :] * (1 + 0.05 * n1[..., None] + 0.035 * n2[..., None])
    rgb -= fib[..., None] * 20
    tono = np.array([0.82, 0.70, 0.48])  # amarillento/ocre por envejecimiento
    rgb = rgb * (1 - envejecido * (0.20 * borde + 0.22 * manchas)[..., None] * (1 - tono)[None, None, :] * 1.6)
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))


def mesa(w, h, seed):
    """Superficie de escritorio oscura con veta de madera muy sutil."""
    r = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    warp = ruido_suave(h, w, 260, seed) * 60
    veta = np.sin((yy + warp * 3) / 3.1 + ruido_suave(h, w, 40, seed + 1) * 14) * 0.5 + 0.5
    veta = veta ** 4 * (0.4 + ruido_suave(h, w, 120, seed + 5))
    n = ruido_suave(h, w, 40, seed + 2, 3)
    base = TINTA + np.array([22, 16, 9])
    rgb = base[None, None, :] * (1 + 0.10 * veta[..., None] + 0.14 * n[..., None])
    rgb += r.normal(0, 2.0, (h, w, 1))
    cx, cy = w / 2, h / 2
    vig = 1 - 0.35 * (((xx - cx) / cx) ** 2 + ((yy - cy) / cy) ** 2) / 2
    rgb *= vig[..., None]
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))


def grano(size, seed):
    r = np.random.default_rng(seed)
    g = r.normal(128, 38, (size, size))
    a = np.full((size, size), 40, np.uint8)
    return Image.merge("LA", [Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)), Image.fromarray(a)])


def mancha_cafe(size, seed):
    r = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:size, 0:size].astype(float)
    c = size / 2
    ang = np.arctan2(yy - c, xx - c)
    rad = np.hypot(xx - c, yy - c) / (size * 0.42)
    wob = 1 + 0.03 * np.sin(ang * 3 + r.uniform(0, 6)) + 0.02 * np.sin(ang * 7 + r.uniform(0, 6))
    rr = rad / wob
    anillo = np.exp(-((rr - 1) / 0.025) ** 2) * 0.9 + np.clip(1 - rr, 0, 1) * 0.12
    anillo *= np.clip(0.6 + 0.6 * ruido_suave(size, size, 60, seed), 0, 1)
    gap = (np.sin(ang - r.uniform(0, 6)) > 0.75)
    anillo[gap & (rr > 0.9)] *= 0.25
    col = np.array([120, 78, 35], np.uint8)
    rgba = np.zeros((size, size, 4), np.uint8)
    rgba[..., :3] = col
    rgba[..., 3] = np.clip(anillo * 120, 0, 255).astype(np.uint8)
    return Image.fromarray(rgba).filter(ImageFilter.GaussianBlur(1.2))


def tinta_mascara(w, h, seed):
    """Máscara de tinta irregular (blanco = tinta) para sellos y rotulador."""
    n = ruido_suave(h, w, 10, seed, 3) + 0.6 * ruido_suave(h, w, 60, seed + 1, 2)
    m = np.clip((n + 0.32) * 4, 0, 1)
    r = np.random.default_rng(seed + 2)
    m *= (r.random((h, w)) > 0.03)
    a = (m * 255).astype(np.uint8)
    return Image.merge("LA", [Image.new("L", (w, h), 255), Image.fromarray(a)])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for i, (w, h, env) in enumerate([(1400, 1800, 0.6), (1800, 1300, 0.8), (1200, 900, 0.5)], 1):
        papel(w, h, 100 + i, env).save(OUT / f"papel_{i}.jpg", quality=90)
        print("papel", i)
    papel(1600, 1100, 120, 0.5, base=np.array([0xF3, 0xEC, 0xDC], float)).save(OUT / "papel_claro.jpg", quality=90)
    manila = PAPEL * 0.55 + MOSTAZA * 0.45
    papel(2000, 1400, 130, 0.7, base=manila).save(OUT / "manila.jpg", quality=90)
    mesa(2400, 1500, 140).save(OUT / "mesa.jpg", quality=88)
    grano(512, 150).save(OUT / "grano.png")
    mancha_cafe(600, 160).save(OUT / "cafe.png")
    tinta_mascara(800, 400, 170).save(OUT / "tinta.png")
    print("ok")


if __name__ == "__main__":
    main()

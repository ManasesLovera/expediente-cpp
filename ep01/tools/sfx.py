#!/usr/bin/env python3
"""SFX propios del expediente: papel, sello, máquina de escribir, cinta y whoosh.
Varias tomas por tipo (semillas distintas). Salida: ep01/audio/sfx/*.wav (48 kHz mono)."""
from pathlib import Path

import numpy as np

from dsp import SR, env_adsr, exp_decay, fft_convolve, normalize, reverb_ir, rng, spectral_filter, \
    sweep_filter, t_axis, write_wav

OUT = Path(__file__).resolve().parent.parent / "audio" / "sfx"
ROOM = reverb_ir(0.35, 7, damp_hz=6000)  # cuarto pequeño: escritorio de archivo


def room(x: np.ndarray, wet: float = 0.12) -> np.ndarray:
    y = fft_convolve(x, ROOM)[:len(x) + len(ROOM) - 1]
    return np.concatenate([x, np.zeros(len(ROOM) - 1)]) * (1 - wet) + y * wet


def papel(seed: int, dur: float = 0.7) -> np.ndarray:
    """Hoja deslizándose/arrugándose: ruido granular con crujidos."""
    r = rng(seed)
    n = int(dur * SR)
    base = spectral_filter(r.standard_normal(n), lo=1500, hi=9000)
    grains = np.zeros(n)
    for _ in range(int(40 * dur)):
        p = r.integers(0, n - 400)
        L = r.integers(80, 400)
        grains[p:p + L] += r.standard_normal(L) * np.hanning(L) * r.uniform(0.5, 2.0)
    grains = spectral_filter(grains, lo=2500, hi=12000)
    e = env_adsr(n, r.uniform(0.03, 0.12), 0.15, 0.55, dur * 0.45)
    return normalize(room((0.5 * base + grains) * e), -3)


def hoja(seed: int, dur: float = 0.9) -> np.ndarray:
    """Hoja que pasa: barrido de aire + roce de papel."""
    r = rng(seed)
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    centers = 600 + 3500 * np.sin(np.pi * t) ** 1.5
    air = sweep_filter(r.standard_normal(n), centers, q=1.2)
    e = np.sin(np.pi * t) ** 2
    return normalize(room(air * e + 0.35 * papel(seed + 100, dur)[:n] * e), -3)


def sello(seed: int) -> np.ndarray:
    """Golpe de sello de goma sobre madera."""
    r = rng(seed)
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    f0 = r.uniform(62, 78)
    thump = np.sin(2 * np.pi * (f0 * t + 40 * (1 - np.exp(-t / 0.02)) * 0.02)) * exp_decay(n, 0.09)
    knock = sum(np.sin(2 * np.pi * f * t) * exp_decay(n, d) * a
                for f, d, a in [(r.uniform(180, 230), 0.05, 0.6), (r.uniform(420, 520), 0.03, 0.35),
                                (r.uniform(900, 1100), 0.015, 0.2)])
    click = spectral_filter(r.standard_normal(n), lo=1500, hi=8000) * exp_decay(n, 0.004)
    rubber = spectral_filter(r.standard_normal(n), lo=300, hi=2500) * exp_decay(n, 0.025) * 0.3
    return normalize(room(1.0 * thump + knock + 0.7 * click + rubber, 0.18), -1)


def tecla(seed: int) -> np.ndarray:
    """Una tecla de máquina de escribir: golpe metálico + tipo sobre el rodillo."""
    r = rng(seed)
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    hit = spectral_filter(r.standard_normal(n), lo=1800, hi=10000) * exp_decay(n, 0.003)
    ping = sum(np.sin(2 * np.pi * f * t) * exp_decay(n, 0.012) * a
               for f, a in [(r.uniform(2400, 3200), 0.25), (r.uniform(4500, 5600), 0.12)])
    body = np.sin(2 * np.pi * r.uniform(140, 190) * t) * exp_decay(n, 0.02) * 0.5
    late = np.zeros(n)
    k = int(r.uniform(0.025, 0.04) * SR)
    late[k:] = spectral_filter(r.standard_normal(n - k), lo=900, hi=5000) * exp_decay(n - k, 0.004) * 0.5
    return normalize(hit + ping + body + late, -2)


def tecleo(seed: int, golpes: int, cps: float = 11.0) -> np.ndarray:
    """Ráfaga de tecleo con ritmo humano."""
    r = rng(seed)
    dur = golpes / cps + 0.3
    out = np.zeros(int(dur * SR))
    pos = 0.0
    for i in range(golpes):
        k = tecla(seed * 100 + i) * r.uniform(0.55, 1.0)
        p = int(pos * SR)
        out[p:p + len(k)] += k[:len(out) - p]
        pos += (1 / cps) * r.uniform(0.55, 1.6)
        if pos * SR >= len(out) - 2000:
            break
    return normalize(room(out, 0.1), -3)


def campana(seed: int) -> np.ndarray:
    """Campanilla de fin de línea + retorno de carro."""
    r = rng(seed)
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = r.uniform(2050, 2250)
    bell = sum(np.sin(2 * np.pi * f * m * t) * exp_decay(n, 0.5 / m) * a
               for m, a in [(1, 1), (2.76, 0.4), (5.4, 0.15)])
    ret = np.zeros(n)
    s = int(0.35 * SR)
    L = int(0.45 * SR)
    ratchet = np.zeros(L)
    for k in range(0, L, int(SR / r.uniform(55, 70))):
        ratchet[k:k + 300] += r.standard_normal(min(300, L - k)) * exp_decay(min(300, L - k), 0.002)
    ret[s:s + L] = spectral_filter(ratchet, lo=800, hi=7000) * np.linspace(0.6, 1, L)
    ret[s + L:s + L + 4000] += tecla(seed + 9)[:4000] * 1.2
    return normalize(room(0.45 * bell + ret, 0.15), -2)


def cinta(seed: int, dur: float = 0.55) -> np.ndarray:
    """Cinta adhesiva que se despega/arranca: ruido rugoso modulado."""
    r = rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    rate = r.uniform(70, 120) * (1 + 0.6 * t / dur)
    am = (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * np.cumsum(rate) / SR))) * r.uniform(0.6, 1, n)
    z = spectral_filter(r.standard_normal(n), lo=700, hi=7000) * am
    e = env_adsr(n, 0.02, 0.05, 0.9, 0.08)
    tear = np.zeros(n)
    tear[-int(0.05 * SR):] = spectral_filter(r.standard_normal(int(0.05 * SR)), lo=2000, hi=11000) \
        * exp_decay(int(0.05 * SR), 0.01) * 1.5
    return normalize(room(z * e + tear, 0.1), -3)


def whoosh(seed: int, dur: float = 0.8, up: bool = True) -> np.ndarray:
    r = rng(seed)
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    shape = t ** 2 if up else (1 - t) ** 0.5
    centers = 300 + 4000 * (shape if up else 1 - t)
    x = sweep_filter(r.standard_normal(n), centers, q=0.9)
    e = np.sin(np.pi * np.clip(t * (1.15 if up else 1), 0, 1)) ** 1.5
    return normalize(room(x * e, 0.25), -3)


def carpeta(seed: int) -> np.ndarray:
    """Carpeta de cartón que se cierra/abre: aire grave + golpe suave."""
    r = rng(seed)
    n = int(0.8 * SR)
    t = np.arange(n) / SR
    air = sweep_filter(r.standard_normal(n), 200 + 1500 * np.sin(np.pi * np.linspace(0, 1, n)), q=1)
    air *= np.sin(np.pi * np.clip(t / 0.55, 0, 1)) ** 2
    flop = np.zeros(n)
    k = int(0.5 * SR)
    flop[k:] = (np.sin(2 * np.pi * 95 * t[:n - k]) * exp_decay(n - k, 0.05)
                + spectral_filter(r.standard_normal(n - k), lo=400, hi=3000) * exp_decay(n - k, 0.01) * 0.6)
    return normalize(room(0.6 * air + flop, 0.15), -2)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    tomas = {
        "papel": [papel(s, d) for s, d in [(1, 0.6), (2, 0.8), (3, 0.5), (4, 0.7)]],
        "hoja": [hoja(s, d) for s, d in [(11, 0.9), (12, 0.75), (13, 1.0)]],
        "sello": [sello(s) for s in (21, 22, 23)],
        "tecleo": [tecleo(s, g) for s, g in [(31, 6), (32, 10), (33, 14), (34, 20)]],
        "campana": [campana(41)],
        "cinta": [cinta(s, d) for s, d in [(51, 0.5), (52, 0.6), (53, 0.45)]],
        "whoosh": [whoosh(s, d, u) for s, d, u in [(61, 0.8, True), (62, 0.6, True), (63, 0.9, False)]],
        "carpeta": [carpeta(s) for s in (71, 72)],
    }
    for nombre, lista in tomas.items():
        for i, x in enumerate(lista, 1):
            write_wav(OUT / f"{nombre}_{i}.wav", x * 0.9)
            print(f"{nombre}_{i}.wav {len(x) / SR:.2f}s")


if __name__ == "__main__":
    main()

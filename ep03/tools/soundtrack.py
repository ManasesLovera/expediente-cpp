#!/usr/bin/env python3
"""Soundtrack original 'documental de investigación' que evoluciona por capítulo.
Re menor, 84 BPM. Lee video/timing.json para alinear los cambios de capítulo.
Salida: ep03/audio/musica.wav (48 kHz estéreo)."""
import json
from pathlib import Path

import numpy as np

from dsp import SR, exp_decay, fft_convolve, normalize, reverb_ir, rng, spectral_filter, write_wav

EP = Path(__file__).resolve().parent.parent
BPM = 84
BEAT = 60 / BPM
R = rng(1979)

NOTAS = {"C": 0, "C#": 1, "D": 2, "Eb": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "A": 9, "Bb": 10, "B": 11}


def hz(nombre: str, octava: int) -> float:
    return 440.0 * 2 ** ((NOTAS[nombre] + 12 * (octava + 1) - 69) / 12)


ACORDES = {  # raíz, tercera, quinta (+ color)
    "Dm": ["D", "F", "A"], "Bb": ["Bb", "D", "F"], "A": ["A", "C#", "E"], "Am": ["A", "C", "E"],
    "F": ["F", "A", "C"], "C": ["C", "E", "G"], "Gm": ["G", "Bb", "D"], "Dsus": ["D", "G", "A"],
    "D5": ["D", "A", "D"],
}

# Por capítulo: progresión (1 acorde = 4 tiempos), capas activas y brillo del pad
CAPITULOS = {  # ep03: 10 escenas; misma base de la serie, más brillo y arpegio: el "renacimiento"
    1: dict(prog=["Dm", "Bb", "F", "A"], pulso=True, tic=False, arpe=2, motivo=False, bombo=False, brillo=0.45, nivel=0.9),
    2: dict(prog=["Dm", "F", "C", "Bb"], pulso=False, tic=False, arpe=2, motivo=True, bombo=False, brillo=0.5, nivel=0.85),
    3: dict(prog=["F", "C", "Dm", "Bb"], pulso=False, tic=True, arpe=4, motivo=False, bombo=False, brillo=0.55, nivel=0.8),
    4: dict(prog=["Bb", "F", "Gm", "C"], pulso=False, tic=False, arpe=4, motivo=True, bombo=False, brillo=0.55, nivel=0.8),
    5: dict(prog=["Dm", "Gm", "Bb", "A"], pulso=True, tic=True, arpe=2, motivo=False, bombo=False, brillo=0.5, nivel=0.85),
    6: dict(prog=["F", "Am", "Bb", "C"], pulso=False, tic=True, arpe=4, motivo=True, bombo=False, brillo=0.6, nivel=0.85),
    7: dict(prog=["Gm", "Dm", "Bb", "C"], pulso=False, tic=True, arpe=4, motivo=False, bombo=True, brillo=0.6, nivel=0.85),
    8: dict(prog=["Dm", "Bb", "F", "C"], pulso=True, tic=True, arpe=4, motivo=True, bombo=True, brillo=0.65, nivel=0.9),
    9: dict(prog=["Bb", "F", "C", "Dm"], pulso=False, tic=False, arpe=4, motivo=True, bombo=True, brillo=0.7, nivel=0.9),
    10: dict(prog=["Dm", "Bb", "F", "C"], pulso=False, tic=False, arpe=2, motivo=True, bombo=False, brillo=0.55, nivel=0.85),
}
MOTIVO = [("D", 5, 0, 1), ("F", 5, 1, 1), ("E", 5, 2, 1.5), ("A", 4, 3.5, 2.5)]  # nota, oct, tiempo, dur


def pad(freqs, dur, brillo, seed):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    r = rng(seed)
    for f in freqs:
        for det in (-0.0018, 0.0, 0.0021):
            ph = r.uniform(0, 2 * np.pi)
            kmax = int(2 + brillo * 10)
            for k in range(1, kmax + 1):
                if f * k > 7000:
                    break
                out += np.sin(2 * np.pi * f * (1 + det) * k * t + ph * k) / k ** 1.25
    a = min(1.2, dur / 3)
    env = np.clip(t / a, 0, 1) * np.clip((dur - t) / a, 0, 1)
    return out * env / (len(freqs) * 3)


def piano(f, dur, vel=1.0):
    n = int((dur + 1.5) * SR)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * k * np.sqrt(1 + 0.0004 * k * k) * t) * exp_decay(n, 1.6 / k) / k ** 1.6
            for k in range(1, 7))
    x *= np.clip(t / 0.004, 0, 1)
    return x * vel


def latido(n_samples):
    t = np.arange(n_samples) / SR
    return np.sin(2 * np.pi * (48 * t + 30 * 0.03 * (1 - np.exp(-t / 0.03)))) * exp_decay(n_samples, 0.12)


def tic(seed):
    n = int(0.05 * SR)
    return spectral_filter(rng(seed).standard_normal(n), lo=3000, hi=9000) * exp_decay(n, 0.006)


def bombo():
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    f = 55 + 70 * np.exp(-t / 0.03)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * exp_decay(n, 0.18)


def place(buf, x, t0, gain=1.0):
    i = int(t0 * SR)
    if i < 0:
        x, i = x[-i:], 0
    if i >= len(buf):
        return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[:j - i] * gain


def main():
    timing = json.loads((EP / "video" / "timing.json").read_text())
    total = timing["total"] + 2.0
    N = int(total * SR)
    capas = {k: np.zeros(N) for k in ("pad", "bajo", "arpe", "motivo", "perc")}
    escenas = timing["escenas"]
    for idx, e in enumerate(escenas):
        cfg = CAPITULOS[e["n"]]
        t0 = e["inicio"]
        t1 = escenas[idx + 1]["inicio"] if idx + 1 < len(escenas) else timing["total"]
        compas = 4 * BEAT
        # alinear al compás global para que el pulso no salte
        k0 = int(np.ceil(t0 / BEAT))
        b = k0
        ci = 0
        while b * BEAT < t1:
            nombre = cfg["prog"][ci % len(cfg["prog"])]
            if e["n"] == 10 and b * BEAT > t1 - 6 * BEAT:
                nombre = "D5"
            notas = ACORDES[nombre]
            ini = b * BEAT
            dur = min(compas, t1 - ini) + 0.8
            freqs = [hz(notas[0], 3), hz(notas[1], 3), hz(notas[2], 4), hz(notas[0], 4)]
            place(capas["pad"], pad(freqs, dur, cfg["brillo"], seed=b), ini - 0.4, cfg["nivel"])
            place(capas["bajo"], piano(hz(notas[0], 2), 3.0, 0.5) + 0.0, ini, cfg["nivel"])
            for beat in range(4):
                tb = ini + beat * BEAT
                if tb >= t1:
                    break
                if cfg["pulso"] and beat in (0, 2):
                    place(capas["perc"], latido(int(0.5 * SR)), tb, 0.55)
                    place(capas["perc"], latido(int(0.5 * SR)), tb + 0.22, 0.32)
                if cfg["bombo"] and beat in (0, 2):
                    place(capas["perc"], bombo(), tb, 0.45)
                if cfg["tic"]:
                    for s in range(2):
                        place(capas["perc"], tic(b * 8 + beat * 2 + s), tb + s * BEAT / 2, 0.10 if s else 0.16)
                if cfg["arpe"]:
                    paso = BEAT / cfg["arpe"]
                    for s in range(cfg["arpe"]):
                        nota = notas[(beat * cfg["arpe"] + s) % 3]
                        place(capas["arpe"], piano(hz(nota, 5), 0.6, 0.25), tb + s * paso,
                              R.uniform(0.7, 1.0))
            if cfg["motivo"] and (b - k0) % 16 == 0:
                for nota, octv, beat_off, d in MOTIVO:
                    place(capas["motivo"], piano(hz(nota, octv), d * BEAT, 0.6), ini + beat_off * BEAT)
            b += 4
            ci += 1
    # mezcla por capas + reverb estéreo
    seco = (0.55 * capas["pad"] + 0.5 * capas["bajo"] + 0.22 * capas["arpe"]
            + 0.45 * capas["motivo"] + 0.6 * capas["perc"])
    seco = spectral_filter(seco, lo=35, hi=12000)
    irL, irR = reverb_ir(2.8, 11, 4500), reverb_ir(2.8, 12, 4500)
    húmedo_src = capas["pad"] * 0.4 + capas["arpe"] * 0.5 + capas["motivo"] * 0.6
    L = seco + 0.35 * fft_convolve(húmedo_src, irL)[:N]
    Rr = seco + 0.35 * fft_convolve(húmedo_src, irR)[:N]
    # panorama leve: arpegio a la izquierda, motivo a la derecha
    L += 0.06 * capas["arpe"] - 0.04 * capas["motivo"]
    Rr += 0.06 * capas["motivo"] - 0.04 * capas["arpe"]
    st = np.stack([L, Rr], axis=1)
    fade = int(3 * SR)
    st[-fade:] *= np.linspace(1, 0, fade)[:, None]
    st[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))[:, None]
    (EP / "audio").mkdir(exist_ok=True)
    write_wav(EP / "audio" / "musica.wav", normalize(st, -3))
    print(f"musica.wav {total:.1f}s")


if __name__ == "__main__":
    main()

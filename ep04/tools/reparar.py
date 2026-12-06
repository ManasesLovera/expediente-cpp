#!/usr/bin/env python3
"""Regenera oraciones sueltas de un párrafo ya narrado y las empalma en su WAV.

Chatterbox a veces alarga una oración corta (relleno o ruido al final). Este script
la vuelve a generar con otras semillas (SEED+1, SEED+2, …) hasta que el ritmo sea
normal y reemplaza solo ese tramo; las pausas de 0,30 s entre oraciones (ceros
exactos) marcan los límites.

Uso (con el Python del venv):
  HILOS=4 nice -n 19 ../test/.venv/bin/python tools/reparar.py esc08_p01:0 esc07_p02:5
"""
import re
import sys

import numpy as np
import soundfile as sf
import torch

import narrar

CPS_MIN, CPS_MAX = 11.0, 21.0  # caracteres por segundo de una oración normal
INTENTOS = 5
TOKENS_S = 25  # tokens de voz de Chatterbox por segundo de audio
LOG = narrar.VOZ / "reparar.log"


def log(msg: str) -> None:
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(msg + "\n")


def tope(m, texto: str) -> int:
    """Limita max_new_tokens (fijo en 1000) a ~1,8× la duración esperada (16 cps):
    un intento que divaga se corta pronto y se descarta."""
    cap = int(TOKENS_S * len(texto) / 16 * 1.8) + 25
    if not hasattr(m.t3, "_inference_orig"):
        m.t3._inference_orig = m.t3.inference
    def inferencia(*a, **kw):
        kw["max_new_tokens"] = min(kw.get("max_new_tokens", 1000), cap)
        return m.t3._inference_orig(*a, **kw)
    m.t3.inference = inferencia
    return cap


def tramos(x: np.ndarray, sr: int) -> list[tuple[int, int]]:
    """Límites (inicio, fin) de cada oración: separadas por ≥ 0,28 s de ceros exactos."""
    cortes, k, n = [], 0, len(x)
    cero = x == 0
    while k < n:
        if cero[k]:
            j = k
            while j < n and cero[j]:
                j += 1
            if (j - k) / sr >= 0.28:
                cortes.append((k, j))
            k = j
        else:
            k += 1
    ini = [0] + [e for _, e in cortes]
    fin = [s for s, _ in cortes] + [n]
    return list(zip(ini, fin))


def hueco_max(wav: torch.Tensor, sr: int) -> float:
    """Silencio interno más largo (s), en ventanas de 10 ms bajo -40 dB."""
    v = int(sr * 0.01)
    x = wav[0]
    n = x.shape[0] // v
    rms = x[: n * v].reshape(n, v).pow(2).mean(1).sqrt()
    bajo = (20 * torch.log10(rms + 1e-9) <= -40).tolist()
    mejor = actual = 0
    for b in bajo:
        actual = actual + 1 if b else 0
        mejor = max(mejor, actual)
    return mejor * 0.01


def main() -> int:
    textos = {f"esc{n:02d}_p{i:02d}": narrar.a_tts(p)
              for n, ps in narrar.escenas().items() for i, p in enumerate(ps, 1)}
    pedidos: dict[str, list[int]] = {}
    for arg in sys.argv[1:]:
        nombre, idx = arg.split(":")
        pedidos.setdefault(nombre, []).append(int(idx))
    m = narrar.modelo()
    for nombre, indices in pedidos.items():
        ruta = narrar.VOZ / f"{nombre}.wav"
        x, sr = sf.read(ruta, dtype="float32")
        ors = narrar.oraciones(textos[nombre])
        lim = tramos(x, sr)
        if len(lim) != len(ors):
            log(f"ERROR {nombre}: {len(lim)} tramos y {len(ors)} oraciones")
            continue
        piezas = [x[a:b] for a, b in lim]
        for idx in indices:
            o = ors[idx]
            cap = tope(m, o)
            mejor = None
            for k in range(1, INTENTOS + 1):
                torch.manual_seed(narrar.SEED + k)
                wav = narrar.recortar(m.generate(o, language_id="es"), m.sr)
                dur = wav.shape[1] / m.sr
                cps, hueco = len(o) / dur, hueco_max(wav, m.sr)
                cortado = dur >= cap / TOKENS_S * 0.9
                log(f"  {nombre} s{idx} semilla {narrar.SEED + k}: {dur:.2f}s {cps:.1f}cps "
                    f"hueco {hueco:.2f}s{' CORTADO' if cortado else ''}")
                nota = abs(cps - 16) + (10 if hueco > 0.6 else 0) + (20 if cortado else 0)
                if mejor is None or nota < mejor[0]:
                    mejor = (nota, wav)
                if CPS_MIN <= cps <= CPS_MAX and hueco <= 0.6 and not cortado:
                    break
            antes = len(piezas[idx]) / sr
            piezas[idx] = mejor[1][0].numpy()
            log(f"OK {nombre} s{idx}: {antes:.2f}s -> {len(piezas[idx]) / sr:.2f}s nota {mejor[0]:.1f} «{o}»")
        pausa = np.zeros(int(sr * narrar.PAUSA_ORACION), dtype="float32")
        salida = []
        for i, p in enumerate(piezas):
            if i:
                salida.append(pausa)
            salida.append(p)
        sf.write(ruta, np.concatenate(salida), sr, subtype="PCM_16")
        log(f"ESCRITO {ruta.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Edición de pausas + tiempos reales de la narración.

1. Por párrafo: detecta silencios (ffmpeg silencedetect), recorta bordes y limita
   cada pausa interna a PAUSA_MAX (no cambia velocidad ni tono de la voz).
2. Alinea cada cláusula del guion (cortes en , . : ; ? !) con los silencios reales.
3. Monta escNN.wav por escena (48 kHz) en voz/final/ con entrada y cola,
   y escribe video/timing.json (tiempos globales y por escena) + ep03/subtitulos.srt.
"""
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from narrar import a_tts, escenas  # noqa: E402

EP = Path(__file__).resolve().parent.parent
VOZ = EP / "voz"
FINAL = VOZ / "final"
SR = 48000
PAUSA_MAX = 0.42      # pausa interna máxima (s)
PAUSA_PARRAFO = 0.75  # silencio entre párrafos
PAUSA_INTRO = 1.6     # tras el párrafo de intro de tema (escenas >= 2): respiro antes de explicar
ENTRADA = {1: 0.6}    # segundos antes de la voz (por defecto 1.4: la ficha de capítulo cae primero)
COLA = 1.3            # segundos tras la voz antes del corte de escena
COLA_ESC = {1: 4.6, 10: 4.0}  # ep03: carpeta de título (1) y despedida (10) necesitan tiempo de lectura
FADE = int(0.008 * SR)


def cargar(path: Path) -> np.ndarray:
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1",
                                   "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32).astype(np.float64)


def silencios(path: Path) -> list[tuple[float, float]]:
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af",
                          "silencedetect=noise=-38dB:d=0.15", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
    fin = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", str(path)]))
    if len(fin) < len(ini):
        fin.append(dur)
    return list(zip(ini, fin)), dur


def clausulas(texto: str) -> list[str]:
    return [c for c in re.split(r"(?<=[,.;:?!])\s+", texto.strip()) if c]


def editar_parrafo(path: Path):
    """Devuelve (audio editado, lista de pausas internas en el tiempo editado (ini, fin), duración)."""
    x = cargar(path)
    sil, dur = silencios(path)
    # segmentos de voz = complemento de silencios
    voz, t = [], 0.0
    for a, b in sil:
        if a > t + 1e-3:
            voz.append((t, a))
        t = b
    if t < dur - 1e-3:
        voz.append((t, dur))
    out, pausas, cur = [], [], 0.0
    for i, (a, b) in enumerate(voz):
        a0 = max(0.0, a - 0.03)
        b0 = min(dur, b + 0.06)
        seg = x[int(a0 * SR):int(b0 * SR)].copy()
        seg[:FADE] *= np.linspace(0, 1, FADE)
        seg[-FADE:] *= np.linspace(1, 0, FADE)
        if i:
            hueco = min(PAUSA_MAX, voz[i][0] - voz[i - 1][1])
            hueco = max(hueco - 0.09, 0.05)
            pausas.append((cur, cur + hueco))
            out.append(np.zeros(int(hueco * SR)))
            cur += hueco
        out.append(seg)
        cur += len(seg) / SR
    y = np.concatenate(out)
    return y, pausas, len(y) / SR


def alinear(clas_tts: list[str], pausas, dur: float) -> list[tuple[float, float]]:
    """Tiempos (ini, fin) por cláusula: reparto proporcional por caracteres, ajustado
    al silencio real más cercano en cada frontera."""
    largos = np.array([len(c) for c in clas_tts], float)
    fr = np.cumsum(largos)[:-1] / largos.sum()
    habla = dur - sum(b - a for a, b in pausas)
    fronteras, usadas = [], set()
    for f in fr:
        esperado = f * habla
        # convertir tiempo de habla a tiempo real sumando pausas previas
        t_real, acc = esperado, 0.0
        for a, b in pausas:
            if a - acc <= esperado:
                acc += b - a
        t_real = esperado + acc
        cand = [(abs((a + b) / 2 - t_real), k) for k, (a, b) in enumerate(pausas) if k not in usadas]
        if cand and min(cand)[0] < 1.6:
            k = min(cand)[1]
            usadas.add(k)
            fronteras.append(pausas[k])
        else:
            fronteras.append((t_real, t_real))
    fronteras.sort()
    tiempos, ini = [], 0.0
    for a, b in fronteras:
        tiempos.append((ini, a))
        ini = b
    tiempos.append((ini, dur))
    return tiempos


def srt_t(s: float) -> str:
    ms = int(round(s * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s_, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s_:02d},{ms:03d}"


def partir_lineas(txt: str, ancho: int = 42) -> str:
    if len(txt) <= ancho:
        return txt
    palabras, mejor = txt.split(), None
    for i in range(1, len(palabras)):
        a, b = " ".join(palabras[:i]), " ".join(palabras[i:])
        score = max(len(a), len(b))
        if mejor is None or score < mejor[0]:
            mejor = (score, a + "\n" + b)
    return mejor[1]


def main() -> int:
    FINAL.mkdir(exist_ok=True)
    guion = escenas()
    t_global = 0.0
    timing = {"fps": 30, "escenas": []}
    subs = []
    for n, parrafos in guion.items():
        entrada = ENTRADA.get(n, 1.4)
        piezas = [np.zeros(int(entrada * SR))]
        cur = entrada
        clas_esc = []
        for i, original in enumerate(parrafos, 1):
            wav = VOZ / f"esc{n:02d}_p{i:02d}.wav"
            y, pausas, dur = editar_parrafo(wav)
            orig = re.sub(r"\s*\[F\d+\]", "", original)
            c_orig = clausulas(orig)
            c_tts = [a_tts(c) for c in c_orig]
            for (a, b), txt in zip(alinear(c_tts, pausas, dur), c_orig):
                clas_esc.append({"texto": txt, "ini": round(cur + a, 3), "fin": round(cur + b, 3), "parrafo": i})
            piezas.append(y)
            cur += dur
            if i < len(parrafos):
                pausa = PAUSA_INTRO if (i == 1 and n >= 2) else PAUSA_PARRAFO
                piezas.append(np.zeros(int(pausa * SR)))
                cur += pausa
        voz_fin = cur
        piezas.append(np.zeros(int(COLA_ESC.get(n, COLA) * SR)))
        audio = np.concatenate(piezas)
        dur_esc = round(len(audio) / SR, 3)
        # redondear la escena a frames enteros
        frames = int(np.ceil(dur_esc * 30))
        dur_esc = frames / 30
        audio = np.pad(audio, (0, max(0, frames * (SR // 30) - len(audio))))[:frames * (SR // 30)]
        with wave.open(str(FINAL / f"esc{n:02d}.wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes())
        timing["escenas"].append({"n": n, "inicio": round(t_global, 4), "dur": round(dur_esc, 4),
                                  "voz_ini": entrada, "voz_fin": round(voz_fin, 3), "clausulas": clas_esc})
        for c in clas_esc:
            subs.append((t_global + c["ini"], t_global + c["fin"], c["texto"]))
        t_global += dur_esc
    timing["total"] = round(t_global, 4)
    (EP / "video" / "timing.json").write_text(json.dumps(timing, indent=1, ensure_ascii=False) + "\n")

    # Subtítulos: unir cláusulas cortas hasta ~84 caracteres (2 líneas)
    bloques = []
    for ini, fin, txt in subs:
        if bloques and len(bloques[-1][2]) + 1 + len(txt) <= 84 and ini - bloques[-1][1] < 0.6 \
                and not bloques[-1][2].endswith((".", "?", "!")):
            bloques[-1] = (bloques[-1][0], fin, bloques[-1][2] + " " + txt)
        else:
            bloques.append((ini, fin, txt))
    lineas = []
    for k, (ini, fin, txt) in enumerate(bloques, 1):
        fin = max(fin + 0.15, ini + 1.2)
        if k < len(bloques):
            fin = min(fin, bloques[k][0] - 0.04)
        lineas += [str(k), f"{srt_t(ini)} --> {srt_t(fin)}", partir_lineas(txt), ""]
    (EP / "subtitulos.srt").write_text("\n".join(lineas), encoding="utf-8")
    for e in timing["escenas"]:
        print(f"esc{e['n']:02d} inicio {e['inicio']:7.2f}  dur {e['dur']:6.2f}  cláusulas {len(e['clausulas'])}")
    print(f"TOTAL {timing['total']:.2f}s = {timing['total'] / 60:.2f} min; {len(bloques)} subtítulos")
    return 0


if __name__ == "__main__":
    sys.exit(main())

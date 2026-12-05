#!/usr/bin/env python3
"""Mezcla final: voz + música (ducking y carve bajo la voz) + SFX en sus cues.
Master a -14 LUFS integrados, true peak <= -1 dBTP (ffmpeg loudnorm en dos pasadas).
Salidas: audio/stems/*.wav, audio/mezcla_master.wav y video/assets/audio/mezcla.wav."""
import json
import re
import subprocess
import wave
from pathlib import Path

import numpy as np

EP = Path(__file__).resolve().parent.parent
SR = 48000
TIMING = json.loads((EP / "video" / "timing.json").read_text())
N = int(round(TIMING["total"] * SR))
STEMS = EP / "audio" / "stems"


def leer(path: Path, ch: int) -> np.ndarray:
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", str(ch),
                                   "-ar", str(SR), "-"])
    x = np.frombuffer(raw, np.float32)
    return x.reshape(-1, ch) if ch > 1 else x


def escribir(path: Path, x: np.ndarray) -> None:
    x = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1 if x.ndim == 1 else x.shape[1])
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def lufs(path: Path) -> float:
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[0-9.]+) LUFS", log)[-1])


def envolvente(x: np.ndarray, ataque: float, liberacion: float) -> np.ndarray:
    """Seguidor de envolvente por bloques de 10 ms (rápido en numpy)."""
    blk = int(0.01 * SR)
    nb = int(np.ceil(len(x) / blk))
    pad = np.pad(np.abs(x), (0, nb * blk - len(x)))
    rms = np.sqrt(np.mean(pad.reshape(nb, blk) ** 2, axis=1))
    a = np.exp(-0.01 / ataque)
    r = np.exp(-0.01 / liberacion)
    env = np.zeros(nb)
    e = 0.0
    for i, v in enumerate(rms):
        c = a if v > e else r
        e = c * e + (1 - c) * v
        env[i] = e
    return np.repeat(env, blk)[:len(x)]


def banda(x: np.ndarray, lo: float, hi: float) -> np.ndarray:
    """Paso banda por FFT en bloques grandes con solapamiento (estéreo)."""
    out = np.zeros_like(x)
    L = SR * 8
    hop = L // 2
    win = np.hanning(L)[:, None]
    f = np.fft.rfftfreq(L, 1 / SR)
    g = ((f >= lo) & (f < hi)).astype(float)
    g = np.convolve(g, np.ones(40) / 40, mode="same")[:, None]
    xp = np.pad(x, ((0, L), (0, 0)))
    for s in range(0, len(x), hop):
        seg = xp[s:s + L] * win
        out_seg = np.fft.irfft(np.fft.rfft(seg, axis=0) * g, L, axis=0) * win
        end = min(len(out), s + L)
        out[s:end] += out_seg[:end - s]
    return out / 0.75


def main() -> None:
    STEMS.mkdir(parents=True, exist_ok=True)
    # --- Voz
    voz = np.zeros(N, np.float32)
    for e in TIMING["escenas"]:
        v = leer(EP / "voz" / "final" / f"esc{e['n']:02d}.wav", 1)
        i = int(round(e["inicio"] * SR))
        voz[i:i + len(v)] += v[:N - i]
    escribir(STEMS / "voz.wav", voz)
    g_voz = 10 ** ((-16.0 - lufs(STEMS / "voz.wav")) / 20)
    voz *= g_voz

    # --- Música: nivel base, carve (1–4 kHz) y ducking con la envolvente de la voz
    mus = leer(EP / "audio" / "musica.wav", 2)[:N]
    mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
    escribir(STEMS / "musica_base.wav", mus)
    g_mus = 10 ** ((-24.0 - lufs(STEMS / "musica_base.wav")) / 20)
    mus = mus * g_mus
    env = envolvente(voz, 0.03, 0.45)
    activa = np.clip((20 * np.log10(env + 1e-9) + 45) / 15, 0, 1)  # 0 = silencio, 1 = voz plena
    duck = 10 ** ((-9.0 * activa) / 20)
    carve = 10 ** ((-5.0 * activa) / 20)
    medios = banda(mus, 1000, 4000)
    mus = (mus - medios) + medios * carve[:, None]
    mus = mus * duck[:, None]
    escribir(STEMS / "musica_duck.wav", mus)

    # --- SFX: rotación de tomas por tipo
    cues = json.loads((EP / "audio" / "cues.json").read_text())
    tomas = {}
    for p in sorted((EP / "audio" / "sfx").glob("*.wav")):
        tomas.setdefault(p.stem.rsplit("_", 1)[0], []).append(leer(p, 1))
    rot = {k: 0 for k in tomas}
    sfx = np.zeros(N, np.float32)
    base_gain = {"papel": 0.55, "hoja": 0.6, "sello": 0.75, "tecleo": 0.42, "cinta": 0.5, "whoosh": 0.4,
                 "carpeta": 0.6, "campana": 0.5}
    for c in cues:
        nombre = c["name"]
        if nombre not in tomas:
            continue
        if nombre == "tecleo":
            d = c.get("dur", 1.0)
            cand = sorted(tomas["tecleo"], key=lambda x: abs(len(x) / SR - d))
            x = cand[rot["tecleo"] % min(2, len(cand))].copy()
            L = int(min(len(x), (d + 0.15) * SR))
            x = x[:L]
            fade = min(L, int(0.08 * SR))
            x[-fade:] *= np.linspace(1, 0, fade)
        else:
            lista = tomas[nombre]
            x = lista[rot[nombre] % len(lista)]
        rot[nombre] += 1
        i = int(round(c["t"] * SR))
        if i >= N:
            continue
        j = min(N, i + len(x))
        sfx[i:j] += x[:j - i] * base_gain.get(nombre, 0.5) * c.get("gain", 1.0)
    sfx_duck = 10 ** ((-4.0 * activa) / 20)
    sfx *= sfx_duck
    escribir(STEMS / "sfx.wav", sfx)

    # --- Suma (voz centrada, SFX ligeramente abiertos)
    mix = np.zeros((N, 2), np.float32)
    mix += voz[:, None]
    mix += mus
    mix[:, 0] += sfx * 0.95
    mix[:, 1] += sfx * 0.85
    pre = EP / "audio" / "mezcla_pre.wav"
    escribir(pre, mix * 0.5)

    # --- Master: loudnorm en dos pasadas
    p1 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(pre), "-af",
                         "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    m = json.loads(p1[p1.rindex("{"):p1.rindex("}") + 1])
    filtro = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
              f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:"
              f"linear=true:print_format=summary")
    master = EP / "audio" / "mezcla_master.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af", filtro, "-ar", str(SR), "-c:a", "pcm_s16le",
                    str(master)], check=True)
    dest = EP / "video" / "assets" / "audio" / "mezcla.wav"
    dest.write_bytes(master.read_bytes())
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(master), "-af", "ebur128=peak=true",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    print("Ganancias: voz %.1f dB, música %.1f dB" % (20 * np.log10(g_voz), 20 * np.log10(g_mus)))
    print("\n".join(log.strip().splitlines()[-12:]))


if __name__ == "__main__":
    main()

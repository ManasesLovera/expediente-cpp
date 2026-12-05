"""Utilidades DSP mínimas con numpy (sin scipy) para soundtrack y SFX."""
import wave

import numpy as np

SR = 48000


def t_axis(dur: float) -> np.ndarray:
    return np.arange(int(dur * SR)) / SR


def rng(seed: int) -> np.random.Generator:
    return np.random.default_rng(seed)


def spectral_filter(x: np.ndarray, lo: float | None = None, hi: float | None = None,
                    tilt_db_per_oct: float = 0.0) -> np.ndarray:
    """Filtro estático en dominio de frecuencia (paso banda suave + inclinación)."""
    n = len(x)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    g = np.ones_like(f)
    if lo:
        g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** 4)
    if hi:
        g *= 1 / np.sqrt(1 + (f / hi) ** 4)
    if tilt_db_per_oct:
        g *= (np.maximum(f, 20) / 1000) ** (tilt_db_per_oct / 6.02)
    return np.fft.irfft(X * g, n)


def sweep_filter(x: np.ndarray, centers: np.ndarray, q: float = 1.5, frame: int = 1024) -> np.ndarray:
    """Paso banda variable en el tiempo (STFT con solapamiento 50 %).
    centers: frecuencia central por muestra (mismo largo que x)."""
    hop = frame // 2
    win = np.hanning(frame)
    pad = np.concatenate([x, np.zeros(frame)])
    out = np.zeros(len(pad))
    f = np.fft.rfftfreq(frame, 1 / SR)
    for start in range(0, len(x), hop):
        seg = pad[start:start + frame] * win
        c = centers[min(start + hop, len(centers) - 1)]
        bw = c / q
        g = np.exp(-0.5 * ((f - c) / bw) ** 2)
        out[start:start + frame] += np.fft.irfft(np.fft.rfft(seg) * g, frame) * win
    return out[:len(x)] / 0.75


def env_adsr(n: int, a: float, d: float, s: float, r: float) -> np.ndarray:
    a_n, d_n, r_n = int(a * SR), int(d * SR), int(r * SR)
    s_n = max(0, n - a_n - d_n - r_n)
    e = np.concatenate([np.linspace(0, 1, a_n, endpoint=False), np.linspace(1, s, d_n, endpoint=False),
                        np.full(s_n, s), np.linspace(s, 0, r_n)])
    return np.pad(e, (0, max(0, n - len(e))))[:n]


def exp_decay(n: int, tau: float) -> np.ndarray:
    return np.exp(-np.arange(n) / (tau * SR))


def fft_convolve(x: np.ndarray, h: np.ndarray) -> np.ndarray:
    n = len(x) + len(h) - 1
    nfft = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(h, nfft), nfft)[:n]


def reverb_ir(dur: float, seed: int, damp_hz: float = 5000) -> np.ndarray:
    r = rng(seed)
    n = int(dur * SR)
    ir = r.standard_normal(n) * np.exp(-np.arange(n) / (dur / 6.9 * SR))
    ir = spectral_filter(ir, lo=150, hi=damp_hz)
    ir[0] = 0
    return ir / np.sqrt(np.sum(ir ** 2))


def normalize(x: np.ndarray, peak_db: float = -1.0) -> np.ndarray:
    m = np.max(np.abs(x)) or 1.0
    return x / m * 10 ** (peak_db / 20)


def write_wav(path, x: np.ndarray) -> None:
    """Escribe WAV PCM16; x mono (n,) o estéreo (n, 2)."""
    x = np.clip(x, -1, 1)
    ch = 1 if x.ndim == 1 else x.shape[1]
    data = (x * 32767).astype("<i2").tobytes()
    with wave.open(str(path), "wb") as w:
        w.setnchannels(ch)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data)

#!/usr/bin/env python3
"""Narración por escena y párrafo con Chatterbox Multilingual (Resemble AI), voz por defecto, seed 1979.

Local, solo CPU. Ejecutar con el Python del venv de pruebas:
  nice -n 19 ../test/.venv/bin/python tools/narrar.py
(narrar.py se importa también desde tiempos.py con el python3 del sistema: torch y chatterbox se cargan solo al generar.)
Uso: narrar.py [escena ...]       # sin argumentos: todas; ej. narrar.py 3 o narrar.py 3.2
Salida en ep04/voz/: escNN_pMM.wav (+ .txt original, .tts.txt enviado),
escNN.wav (párrafos unidos con pausa) y duraciones.json.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

EP = Path(__file__).resolve().parent.parent
VOZ = EP / "voz"
SEED = 1979
PAUSA_ORACION = 0.30  # silencio entre oraciones de un párrafo (tiempos.py lo limita a 0,42 s)
PAUSA_S = 0.55  # silencio entre párrafos

# Orden importa: lo más específico primero. Mantener sincronizado con PRONUNCIACION.md
DICCIONARIO = [
    ("Class Template Argument Deduction", "clas témpleit árguiument dedácshon"),
    ("structured bindings", "estráctchurd báindings"),
    ("fold expressions", "fóuld expréshons"),
    ("fold expression", "fóuld expréshon"),
    ("copy elision", "cópi elíshon"),
    ("if constexpr", "if cónst ex pi ar"),
    ("std::iterator", "estándar íterei tor"),
    ("random_shuffle", "rándom shófol"),
    ("make_greeting", "méik grítin"),
    ("count_spaces", "cáunt spéises"),
    ("maybe_unused", "méibi anyúsd"),
    ("string_view", "estring viú"),
    ("unique_ptr", "iuník pointer"),
    ("auto_ptr", "auto pi ti ar"),
    ("max_users", "max iúsers"),
    ("find_age", "fáind éich"),
    ("value_or", "váliu or"),
    ("result_of", "risált of"),
    ("notes.txt", "nóuts punto te equis te"),
    ("C++11", "ce más más once"),
    ("C++14", "ce más más catorce"),
    ("C++17", "ce más más diecisiete"),
    ("C++20", "ce más más veinte"),
    ("C++", "ce más más"),
    ("fallthrough", "fól zru"),
    ("namespaces", "néim speises"),
    ("filesystem", "fáil sístem"),
    ("sanitizer", "sánitaiser"),
    ("constexpr", "cónst ex pi ar"),
    ("nodiscard", "no discárd"),
    ("template", "témpleit"),
    ("describe", "discráib"),
    ("register", "réyister"),
    ("codecvt", "códec ve te"),
    ("nullopt", "nul ópt"),
    ("optional", "óptional"),
    ("variant", "várian"),
    ("strings", "estrings"),
    ("string", "estring"),
    ("header", "jéder"),
    ("inline", "inláin"),
    ("values", "váliuz"),
    ("second", "sécond"),
    ("switch", "suích"),
    ("Ticket", "tíket"),
    ("report", "ripórt"),
    ("vector", "véctor"),
    ("first", "férst"),
    ("score", "scór"),
    ("Boost", "bust"),
    ("name", "néim"),
    ("pair", "per"),
    ("save", "séiv"),
    ("sort", "sórt"),
    ("bool", "búl"),
    ("shop", "shop"),
    ("cart", "cárt"),
    ("tax", "tax"),
    ("sum", "sam"),
    ("any", "éni"),
    ("par", "par"),
    ("CTAD", "ce te a de"),
    ("GCC", "ge ce ce"),
    ("TBB", "te be be"),
    ("ISO", "iso"),
    ("std", "estándar"),
]

UNIDADES = ["", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve",
            "diez", "once", "doce", "trece", "catorce", "quince", "dieciséis", "diecisiete",
            "dieciocho", "diecinueve", "veinte", "veintiuno", "veintidós", "veintitrés",
            "veinticuatro", "veinticinco", "veintiséis", "veintisiete", "veintiocho", "veintinueve"]
DECENAS = {3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta", 8: "ochenta", 9: "noventa"}


def dos_cifras(n: int) -> str:
    if n < 30:
        return UNIDADES[n]
    d, u = divmod(n, 10)
    return DECENAS[d] + (f" y {UNIDADES[u]}" if u else "")


def numero(n: int) -> str:
    if 1900 <= n <= 1999:
        resto = n - 1900
        return "mil novecientos" + (f" {dos_cifras(resto)}" if resto else "")
    if 2000 <= n <= 2099:
        resto = n - 2000
        return "dos mil" + (f" {dos_cifras(resto)}" if resto else "")
    if n < 100:
        return dos_cifras(n)
    raise ValueError(f"número sin regla: {n}")


def a_tts(texto: str) -> str:
    texto = re.sub(r"\s*\[F\d+\]", "", texto)
    texto = texto.replace('"', "").replace("“", "").replace("”", "")
    for orig, dicho in DICCIONARIO:  # sin pegarse a otras palabras (C++ no toca C++98)
        texto = re.sub(r"(?<![\w+])" + re.escape(orig) + r"(?![\w+])", dicho, texto)
    texto = re.sub(r"\bT\b", "te", texto)
    texto = re.sub(r"\bC\b", "ce", texto)
    texto = re.sub(r"\b\d+\b", lambda m: numero(int(m.group())), texto)
    texto = re.sub(r"([.?!:]\s+)ce\b", r"\1Ce", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto[:1].upper() + texto[1:]


def escenas() -> dict[int, list[str]]:
    out: dict[int, list[str]] = {}
    actual = None
    for linea in (EP / "GUION.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"## ESCENA (\d+)", linea)
        if m:
            actual = int(m.group(1))
            out[actual] = []
            continue
        if actual is None or not linea.strip() or linea.startswith(("`", "#", ">", "---")):
            continue
        out[actual].append(linea.strip())
    return out


_MODELO = None


def modelo():
    """Carga Chatterbox Multilingual una sola vez (voz por defecto, conds.pt del modelo)."""
    global _MODELO
    if _MODELO is None:
        import os
        import torch
        torch.set_num_threads(int(os.environ.get("HILOS", "4")))
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        _MODELO = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    return _MODELO


def oraciones(texto: str) -> list[str]:
    """Trozos de oración completa (Chatterbox degrada con textos largos)."""
    return [o for o in re.split(r"(?<=[.?!:])\s+", texto.strip()) if o]


def recortar(wav, sr: int, umbral_db: float = -40.0, margen_s: float = 0.04):
    import torch
    x = wav[0]
    ventana = int(sr * 0.01)
    n = x.shape[0] // ventana
    rms = x[: n * ventana].reshape(n, ventana).pow(2).mean(1).sqrt()
    voz = (20 * torch.log10(rms + 1e-9) > umbral_db).nonzero().flatten()
    if voz.numel() == 0:
        return wav
    m = int(sr * margen_s)
    return wav[:, max(0, voz[0].item() * ventana - m):min(x.shape[0], (voz[-1].item() + 1) * ventana + m)]


def generar(texto_tts: str, destino: Path) -> None:
    """Un WAV por párrafo: cada oración por separado, sin silencios de borde, unidas con PAUSA_ORACION."""
    import torch
    import torchaudio
    m = modelo()
    trozos = []
    for o in oraciones(texto_tts):
        torch.manual_seed(SEED)
        trozos += [recortar(m.generate(o, language_id="es"), m.sr), torch.zeros(1, int(m.sr * PAUSA_ORACION))]
    torchaudio.save(str(destino), torch.cat(trozos[:-1], dim=1), m.sr)


def duracion(wav: Path) -> float:
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(wav)]).strip())


def unir(n: int, partes: list[Path]) -> None:
    lista = VOZ / f"esc{n:02d}.concat.txt"
    silencio = VOZ / "silencio.wav"
    if not silencio.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono",
                        "-t", str(PAUSA_S), "-c:a", "pcm_s16le", str(silencio)], check=True)
    lineas = []
    for i, p in enumerate(partes):
        if i:
            lineas.append(f"file '{silencio.name}'")
        lineas.append(f"file '{p.name}'")
    lista.write_text("\n".join(lineas) + "\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista.name,
                    "-c:a", "pcm_s16le", f"esc{n:02d}.wav"], check=True, cwd=VOZ)
    lista.unlink()


def main() -> int:
    VOZ.mkdir(exist_ok=True)
    todas = escenas()
    args = sys.argv[1:]
    solo_unir = "--unir" in args  # WAV ya generados (p. ej. en Colab): solo escribe textos y une
    args = [a for a in args if a != "--unir"]
    pedidos = args or [str(n) for n in todas]
    for pedido in pedidos:
        n, _, p = pedido.partition(".")
        n = int(n)
        for i, parrafo in enumerate(todas[n], 1):
            if p and int(p) != i:
                continue
            base = VOZ / f"esc{n:02d}_p{i:02d}"
            tts = a_tts(parrafo)
            base.with_suffix(".txt").write_text(re.sub(r"\s*\[F\d+\]", "", parrafo) + "\n", encoding="utf-8")
            base.with_suffix(".tts.txt").write_text(tts + "\n", encoding="utf-8")
            if not solo_unir:
                generar(tts, base.with_suffix(".wav"))
            print(f"OK {base.name}.wav {duracion(base.with_suffix('.wav')):.2f}s", flush=True)
        unir(n, [VOZ / f"esc{n:02d}_p{i:02d}.wav" for i in range(1, len(todas[n]) + 1)])

    durs = {}
    for n, parrafos in todas.items():
        wav = VOZ / f"esc{n:02d}.wav"
        if wav.exists():
            durs[f"esc{n:02d}"] = {"total": round(duracion(wav), 3),
                                   "parrafos": [round(duracion(VOZ / f"esc{n:02d}_p{i:02d}.wav"), 3)
                                                for i in range(1, len(parrafos) + 1)]}
    (VOZ / "duraciones.json").write_text(json.dumps(durs, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(durs, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

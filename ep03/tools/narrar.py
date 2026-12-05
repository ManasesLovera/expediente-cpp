#!/usr/bin/env python3
"""Narración por escena y párrafo con ZONOS3-Mini (voz Rodrigo, seed 1979).

Requiere el servidor zonos3 escuchando en 127.0.0.1:1919 (lo arranca narrar.sh).
Uso: narrar.py [escena ...]       # sin argumentos: todas; ej. narrar.py 3 o narrar.py 3.2
Salida en ep03/voz/: escNN_pMM.wav (+ .txt original, .tts.txt enviado),
escNN.wav (párrafos unidos con pausa) y duraciones.json.
"""
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

EP = Path(__file__).resolve().parent.parent
VOZ = EP / "voz"
SERVER = "http://127.0.0.1:1919/v2/generate"
VOICE_ID = "default_87250baa043e5bba"  # Rodrigo_es_M_1 (ep03: voz masculina)
SEED = 1979
PAUSA_S = 0.55  # silencio entre párrafos

# Orden importa: lo más específico primero. Mantener sincronizado con PRONUNCIACION.md
DICCIONARIO = [
    ("ISO/IEC 14882:2011", "iso"),
    ("Bjarne Stroustrup", "Biárne Stróvstrup"),
    ("C++98", "ce más más noventa y ocho"),
    ("C++03", "ce más más cero tres"),
    ("C++0x", "ce más más cero equis"),
    ("C++11", "ce más más once"),
    ("C++14", "ce más más catorce"),
    ("C++17", "ce más más diecisiete"),
    ("C++", "ce más más"),
    ("std::move", "estándar múv"),
    ("std::array", "estándar arréi"),
    ("rvalue references", "ar váliu réferenses"),
    ("rvalue reference", "ar váliu réferens"),
    ("move semantics", "múv semántics"),
    ("unique_ptr", "iuník pointer"),
    ("shared_ptr", "shérd pointer"),
    ("auto_ptr", "auto pi ti ar"),
    ("make_unique", "méik iuník"),
    ("make_shared", "méik shérd"),
    ("unordered_map", "anórderd máp"),
    ("static_assert", "státic asért"),
    ("static_cast", "státic cást"),
    ("lock_guard", "lók gárd"),
    ("count_if", "cáunt if"),
    ("push_back", "push bák"),
    ("enum class", "ínum clás"),
    ("enums", "ínums"),
    ("decltype", "dékl táip"),
    ("nullptr", "nul pi ti ar"),
    ("NULL", "nul"),
    ("constexpr", "cónst ex pi ar"),
    ("override", "óuver ráid"),
    ("mutex", "miútex"),
    ("future", "fiúcher"),
    ("thread", "zréd"),
    ("join", "yóin"),
    ("terminate", "términeit"),
    ("strings", "estrings"),
    ("string", "estring"),
    ("find", "fáind"),
    ("sort", "sórt"),
    ("map", "máp"),
    ("delete", "dilít"),
    ("new", "niú"),
    ("const", "cónst"),
    ("return", "ritérn"),
    ("float", "flóut"),
    ("int", "int"),
    ("for", "for"),
    ("GCC", "ge ce ce"),
    ("ISO", "iso"),
    ("RAII", "erre a i i"),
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


def generar(texto_tts: str, destino: Path) -> None:
    cuerpo = json.dumps({"text": texto_tts, "language": "es", "stream": False, "format": "wav",
                         "seed": SEED, "speaker_embedding_id": VOICE_ID}).encode()
    req = urllib.request.Request(SERVER, data=cuerpo, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        destino.write_bytes(r.read())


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
    pedidos = sys.argv[1:] or [str(n) for n in todas]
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

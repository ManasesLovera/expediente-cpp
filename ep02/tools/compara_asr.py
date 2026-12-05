#!/usr/bin/env python3
"""Compara el texto enviado al TTS con la transcripción ASR.

Uso: compara_asr.py <texto_referencia.txt> <transcripcion.txt>
Normaliza (minúsculas, sin tildes ni puntuación) y lista palabras omitidas,
añadidas o cambiadas. Las repeticiones aparecen como inserciones.
"""
import difflib
import re
import sys
import unicodedata


def norm(texto: str) -> list[str]:
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    texto = re.sub(r"[^a-z0-9ñ ]+", " ", texto)
    return texto.split()


def main() -> int:
    ref = norm(open(sys.argv[1], encoding="utf-8").read())
    hyp = norm(open(sys.argv[2], encoding="utf-8").read())
    sm = difflib.SequenceMatcher(a=ref, b=hyp, autojunk=False)
    problemas = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        problemas += 1
        a, b = " ".join(ref[i1:i2]), " ".join(hyp[j1:j2])
        etiqueta = {"delete": "OMITIDA", "insert": "AÑADIDA", "replace": "CAMBIO"}[op]
        print(f"{etiqueta:8} guion: «{a}»  →  audio: «{b}»")
    exactas = sum(t.size for t in sm.get_matching_blocks())
    print(f"Coincidencia: {exactas}/{len(ref)} palabras ({100 * exactas / max(1, len(ref)):.1f} %), {problemas} diferencias")
    return 0


if __name__ == "__main__":
    sys.exit(main())

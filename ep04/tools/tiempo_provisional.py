#!/usr/bin/env python3
"""timing.json provisional (sin voz): duración por cláusula proporcional a sus caracteres.

Permite construir y revisar las escenas mientras se genera la narración. tiempos.py lo sobrescribe
con los tiempos reales. Con --lista imprime las cláusulas numeradas como C[k] por escena.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from narrar import a_tts, escenas  # noqa: E402
from tiempos import COLA, COLA_ESC, ENTRADA, PAUSA_INTRO, PAUSA_PARRAFO, clausulas  # noqa: E402

EP = Path(__file__).resolve().parent.parent
CPS = 15.5  # caracteres hablados por segundo (Chatterbox, voz por defecto)
PAUSA_CLA = 0.25

timing, t_global = {"fps": 30, "escenas": [], "provisional": True}, 0.0
for n, parrafos in escenas().items():
    cur = ENTRADA.get(n, 1.4)
    clas = []
    for i, original in enumerate(parrafos, 1):
        orig = re.sub(r"\s*\[F\d+\]", "", original)
        for c in clausulas(orig):
            d = len(a_tts(c)) / CPS
            clas.append({"texto": c, "ini": round(cur, 3), "fin": round(cur + d, 3), "parrafo": i})
            cur += d + PAUSA_CLA
        if i < len(parrafos):
            cur += PAUSA_INTRO if (i == 1 and n >= 2) else PAUSA_PARRAFO
    voz_fin = cur
    dur = round((int((cur + COLA_ESC.get(n, COLA)) * 30) + 1) / 30, 4)
    timing["escenas"].append({"n": n, "inicio": round(t_global, 4), "dur": dur, "voz_ini": ENTRADA.get(n, 1.4),
                              "voz_fin": round(voz_fin, 3), "clausulas": clas})
    t_global += dur
timing["total"] = round(t_global, 4)
(EP / "video" / "timing.json").write_text(json.dumps(timing, indent=1, ensure_ascii=False) + "\n")
print(f"provisional: {t_global:.1f} s = {t_global / 60:.2f} min")
if "--lista" in sys.argv:
    for e in timing["escenas"]:
        print(f"\n== ESCENA {e['n']}  dur {e['dur']:.1f}")
        k = 0
        for c in e["clausulas"]:
            if e["n"] >= 2 and c["parrafo"] == 1:
                print(f"   intro   {c['texto']}")
                continue
            print(f"  C[{k:2d}] p{c['parrafo']} {c['ini']:6.1f}  {c['texto']}")
            k += 1

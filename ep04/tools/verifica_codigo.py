#!/usr/bin/env python3
"""Comprueba que el código y las salidas en pantalla sean idénticos a code/*.cpp y code/salidas/*.log."""
import html
import re
import sys
from pathlib import Path

EP = Path(__file__).resolve().parent.parent
mal = 0
for comp in sorted((EP / "video" / "compositions").glob("s*.html")):
    t = comp.read_text(encoding="utf-8")
    for m in re.finditer(r'<div class="[^"]*\bcode\b[^"]*" data-src="([^"]+)"([^>]*)>(.*?)</div>', t, re.S):
        vis = html.unescape(re.sub(r"<[^>]+>", "", m.group(3)))
        lineas = (EP / "code" / m.group(1)).read_text(encoding="utf-8").rstrip("\n").split("\n")
        rg = re.search(r'data-range="(\d+)-(\d+)"', m.group(2))
        ref = "\n".join(lineas[int(rg.group(1)) - 1:int(rg.group(2))] if rg else lineas)
        ok = vis == ref
        mal += not ok
        print(("OK  " if ok else "MAL ") + f"{comp.name}: {m.group(1)}")
    for m in re.finditer(r'<div class="[^"]*\blog\b[^"]*" data-log="([^"]+)" data-lines="(\d+)-(\d+)"[^>]*>(.*?)</div>', t, re.S):
        vis = html.unescape(m.group(4))
        ref = "\n".join((EP / "code" / "salidas" / m.group(1)).read_text(encoding="utf-8").split("\n")[int(m.group(2)) - 1:int(m.group(3))])
        ok = vis == ref
        mal += not ok
        print(("OK  " if ok else "MAL ") + f"{comp.name}: {m.group(1)} {m.group(2)}-{m.group(3)}")
print("TODO IDÉNTICO" if not mal else f"{mal} diferencias")
sys.exit(1 if mal else 0)

#!/usr/bin/env python3
"""Ensambla la composición HyperFrames a partir de video/src/ y video/timing.json.

- video/src/sN.html  -> video/compositions/sN.html (sub-composición en <template>)
- video/index.html   (escenas + transiciones motivadas por objetos + pista de audio)
- audio/cues.json    (SFX con tiempo global, extraídos ejecutando la coreografía en Node)
"""
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

EP = Path(__file__).resolve().parent.parent
V = EP / "video"
SRC = V / "src"
KIT_CSS = (SRC / "kit.css").read_text(encoding="utf-8")
KIT_JS = (SRC / "kit.js").read_text(encoding="utf-8")
TIMING = json.loads((V / "timing.json").read_text(encoding="utf-8"))
TOTAL = TIMING["total"]

# Transiciones entre escena k y k+1: tipo y rótulo
TRANS = {1: ("recorte", "Antes de C++"), 2: ("hoja", ""), 3: ("sello", "Bell Labs · 1979"),
         4: ("carpeta", "C with Classes"), 5: ("hoja", ""), 6: ("recorte", "Hoy"), 7: ("sello", "Conclusión")}


class Texts(HTMLParser):
    """Texto de los elementos .typed (para el modo headless)."""
    def __init__(self):
        super().__init__()
        self.stack, self.out = [], {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        typed = "typed" in (a.get("class") or "").split()
        self.stack.append((a.get("id"), typed))
        if typed and a.get("id"):
            self.out[a["id"]] = ""

    def handle_endtag(self, tag):
        if self.stack:
            self.stack.pop()

    def handle_data(self, data):
        for ident, typed in self.stack:
            if typed and ident:
                self.out[ident] += data


def parse_src(n: int):
    f = SRC / f"s{n}.html"
    raw = f.read_text(encoding="utf-8") if f.exists() else (
        '<div class="layer" data-p="1"><div class="desk"></div></div>'
        f'<!--OVER--><div class="rotulo">Escena {n} (pendiente)</div><script type="text/scene">K.camSet({{x:960,y:540,z:1}});</script>')
    m = re.search(r'<script type="text/scene">(.*?)</script>', raw, re.S)
    js = m.group(1)
    body = raw[:m.start()] + raw[m.end():]
    style = "\n".join(re.findall(r"<style>(.*?)</style>", body, re.S))
    body = re.sub(r"<style>.*?</style>", "", body, flags=re.S)
    under, _, over = body.partition("<!--OVER-->")
    return style, under.strip(), over.strip(), js


def build_scene(e) -> list:
    n, D = e["n"], e["dur"]
    cid = f"s{n}"
    C = [c["ini"] for c in e["clausulas"]]
    CE = [c["fin"] for c in e["clausulas"]]
    style, under, over, js = parse_src(n)
    p = Texts()
    p.feed(under + over)
    consts = f"const C = {json.dumps(C)}; const CE = {json.dumps(CE)}; const D = {D};"
    html = f"""<!doctype html>
<html lang="es">
  <head><meta charset="UTF-8" /><title>Escena {n}</title></head>
  <body>
    <template>
      <style>
{KIT_CSS}
{style}
      </style>
      <div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080" data-duration="{D}">
{under}
        <div class="top"><div class="lamp"></div><div class="vignette"></div><div class="grain"></div></div>
{over}
      </div>
      <script>
        (function () {{
{KIT_JS}
          {consts}
          const K = hfKit("{cid}", C, CE, {{}});
          const tl = gsap.timeline({{ paused: true }});
{js}
          K.grain(tl, D);
          window.__timelines["{cid}"] = tl;
        }})();
      </script>
    </template>
  </body>
</html>
"""
    (V / "compositions" / f"{cid}.html").write_text(html, encoding="utf-8")
    # SFX headless
    harness = f"""
const noop = () => tlStub; const tlStub = {{ to: noop, fromTo: noop, set: noop, add: noop, call: noop }};
globalThis.gsap = {{ set() {{}}, timeline() {{ return tlStub; }} }};
{KIT_JS}
{consts}
const K = hfKit("{cid}", C, CE, {json.dumps(p.out, ensure_ascii=False)});
const tl = tlStub;
{js}
console.log(JSON.stringify(globalThis.__sfx || []));
"""
    r = subprocess.run(["node", "-e", harness], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:])
        raise SystemExit(f"error en headless s{n}")
    cues = json.loads(r.stdout.strip().splitlines()[-1])
    for c in cues:
        c["t"] = round(c["t"] + e["inicio"], 3)
    return cues


def transiciones():
    html, js, cues = [], [], []
    esc = TIMING["escenas"]
    for k in range(1, len(esc)):
        T = esc[k]["inicio"]
        tipo, rot = TRANS[k]
        cid = f"tr{k}"
        start = round(T - 0.8, 3)
        if tipo == "hoja":
            html.append(f'<div id="{cid}" class="trans">'
                        f'<div id="{cid}-o" class="ov ov-hoja shadow"><div class="ov-cafe"></div></div></div>')
            js.append(f'tl.fromTo("#{cid}-o", {{ x: 2400, rotation: 9 }}, {{ x: -340, rotation: 2, duration: 0.7, ease: "expo.out" }}, {T - 0.72});')
            js.append(f'tl.to("#{cid}-o", {{ x: -2950, rotation: -7, duration: 0.45, ease: "power3.in" }}, {T + 0.06});')
            cues += [{"name": "hoja", "t": round(T - 0.7, 3), "gain": 0.8}, {"name": "whoosh", "t": round(T + 0.05, 3), "gain": 0.35}]
        elif tipo == "recorte":
            html.append(f'<div id="{cid}" class="trans">'
                        f'<div id="{cid}-o" class="ov ov-recorte shadow"><div class="ov-recorte-in" data-torn="lr" data-amp="26">'
                        f'<div class="ov-label anton">{rot}</div><div class="ov-rule"></div></div></div></div>')
            js.append(f'tl.fromTo("#{cid}-o", {{ x: -2900, rotation: -16 }}, {{ x: -360, rotation: -11, duration: 0.72, ease: "expo.out" }}, {T - 0.74});')
            js.append(f'tl.to("#{cid}-o", {{ x: 2500, rotation: -6, duration: 0.46, ease: "power3.in" }}, {T + 0.08});')
            cues += [{"name": "whoosh", "t": round(T - 0.75, 3), "gain": 0.45}, {"name": "papel", "t": round(T - 0.45, 3), "gain": 0.7},
                     {"name": "whoosh", "t": round(T + 0.08, 3), "gain": 0.3}]
        elif tipo == "sello":
            html.append(f'<div id="{cid}" class="trans">'
                        f'<div id="{cid}-o" class="ov ov-sello shadow"><div id="{cid}-s" class="stamp ov-stamp">{rot}</div></div></div>')
            js.append(f'tl.fromTo("#{cid}-o", {{ x: 0, y: 1350, rotation: 3 }}, {{ y: -210, rotation: -1, duration: 0.62, ease: "expo.out" }}, {T - 0.72});')
            js.append(f'tl.fromTo("#{cid}-s", {{ opacity: 0, scale: 2.3 }}, {{ opacity: 0.92, scale: 1, duration: 0.42, ease: "expo.out" }}, {T - 0.18});')
            js.append(f'tl.to("#{cid}-o", {{ y: -1550, rotation: 2, duration: 0.42, ease: "power3.in" }}, {T + 0.8});')
            cues += [{"name": "papel", "t": round(T - 0.7, 3), "gain": 0.7}, {"name": "sello", "t": round(T - 0.12, 3), "gain": 1.0},
                     {"name": "whoosh", "t": round(T + 0.8, 3), "gain": 0.3}]
        elif tipo == "carpeta":
            html.append(f'<div id="{cid}" class="trans ov-persp">'
                        f'<div id="{cid}-o" class="ov ov-carpeta"><div class="ov-tab mono">EXPEDIENTE · {rot}</div>'
                        f'<div class="ov-carpeta-label anton">{rot}</div></div></div>')
            js.append(f'tl.fromTo("#{cid}-o", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01 }}, {T - 0.73});')
            js.append(f'tl.fromTo("#{cid}-o", {{ x: 0, rotationY: -96 }}, {{ x: 0, rotationY: 0, duration: 0.7, ease: "expo.out" }}, {T - 0.72});')
            js.append(f'tl.to("#{cid}-o", {{ opacity: 0, duration: 0.01 }}, {T + 1.01});')
            js.append(f'tl.to("#{cid}-o", {{ rotationY: -96, duration: 0.45, ease: "power3.in" }}, {T + 0.55});')
            cues += [{"name": "carpeta", "t": round(T - 0.75, 3), "gain": 0.8}, {"name": "carpeta", "t": round(T + 0.5, 3), "gain": 0.5}]
    return "\n      ".join(html), "\n      ".join(js), cues


INDEX_CSS = """
      @font-face { font-family: "Anton"; src: url("assets/fonts/Anton-Regular.ttf") format("truetype"); }
      @font-face { font-family: "Courier Prime"; src: url("assets/fonts/CourierPrime-Bold.ttf") format("truetype"); font-weight: 700; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1920px; height: 1080px; overflow: hidden; background: #1B1A17; }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; background: #1B1A17; }
      .scene { position: absolute; inset: 0; }
      .trans { position: absolute; inset: 0; pointer-events: none; }
      .ov { position: absolute; }
      .shadow { filter: drop-shadow(0 30px 40px rgba(12, 11, 10, 0.6)); }
      .ov-hoja { left: 0; top: -210px; width: 2600px; height: 1500px; background: url("assets/tex/papel_2.jpg") center / cover; }
      .ov-cafe { position: absolute; right: 520px; top: 380px; width: 520px; height: 520px; background: url("assets/tex/cafe.png") center / contain no-repeat; }
      .ov-recorte { left: 0; top: -340px; width: 2640px; height: 1760px; }
      .ov-recorte-in { position: absolute; inset: 0; background: url("assets/tex/papel_1.jpg") center / cover; display: flex; flex-direction: column; align-items: center; justify-content: center; }
      .ov-label { font-family: "Anton", sans-serif; font-size: 230px; color: #1B1A17; text-transform: uppercase; line-height: 1; rotate: 11deg; }
      .ov-rule { width: 900px; height: 14px; background: #C8372D; margin-top: 24px; rotate: 11deg; border-radius: 7px; }
      .ov-sello { left: -190px; top: 0; width: 2300px; height: 1500px; background: url("assets/tex/papel_3.jpg") center / cover; }
      .ov-stamp { position: absolute; left: 50%; top: 600px; translate: -50% -50%; rotate: -7deg; color: #C8372D; border: 12px solid currentColor;
        border-radius: 14px; padding: 18px 54px 26px; font-family: "Anton", sans-serif; font-size: 150px; line-height: 1; letter-spacing: 0.04em; white-space: nowrap;
        text-transform: uppercase; -webkit-mask-image: url("assets/tex/tinta.png"); mask-image: url("assets/tex/tinta.png"); -webkit-mask-size: 100% 100%; mask-size: 100% 100%; }
      .ov-persp { perspective: 2600px; }
      .ov-carpeta { left: -60px; top: -40px; width: 2040px; height: 1180px; background: url("assets/tex/manila.jpg") center / cover; transform-origin: 0% 50%;
        border-radius: 10px; box-shadow: 0 30px 60px rgba(12, 11, 10, 0.6); }
      .ov-tab { position: absolute; left: 1220px; top: 120px; padding: 14px 34px; background: #EDE3CF; color: #1B1A17;
        font-family: "Courier Prime", monospace; font-weight: 700; font-size: 34px; letter-spacing: 0.12em; text-transform: uppercase; }
      .ov-carpeta-label { position: absolute; left: 180px; bottom: 200px; font-family: "Anton", sans-serif; font-size: 170px; color: #1B1A17; text-transform: uppercase; }
"""


def main() -> int:
    (V / "compositions").mkdir(exist_ok=True)
    cues = []
    hosts = []
    for e in TIMING["escenas"]:
        cues += build_scene(e)
        cid = f"s{e['n']}"
        hosts.append(f'<div id="{cid}" class="scene" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
                     f'data-start="{e["inicio"]}" data-duration="{e["dur"]}" data-track-index="1" data-width="1920" data-height="1080"></div>')
    th, tj, tc = transiciones()
    cues += tc
    index = f"""<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <title>Expediente C++ #01 — El problema que lo creó</title>
    <script src="assets/js/gsap.min.js"></script>
    <style>{INDEX_CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-width="1920" data-height="1080" data-duration="{TOTAL}">
      {chr(10).join('      ' + h for h in hosts).strip()}
      <div id="trans" class="scene" data-composition-id="trans" data-composition-src="compositions/trans.html" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-width="1920" data-height="1080"></div>
      <audio id="mezcla" src="assets/audio/mezcla.wav" data-start="0" data-duration="{TOTAL}" data-track-index="9" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
    (V / "index.html").write_text(index, encoding="utf-8")
    trans = f"""<!doctype html>
<html lang="es">
  <head><meta charset="UTF-8" /><title>Transiciones</title></head>
  <body>
    <template>
      <style>{INDEX_CSS.replace('url("assets/', 'url("../assets/').replace("html, body { width: 1920px; height: 1080px; overflow: hidden; background: #1B1A17; }", "").replace("#root { position: relative; width: 100%; height: 100%; overflow: hidden; background: #1B1A17; }", "#root { position: absolute; inset: 0; overflow: hidden; pointer-events: none; }")}      </style>
      <div id="root" data-composition-id="trans" data-width="1920" data-height="1080" data-duration="{TOTAL}">
      {th}
      </div>
      <script>
        (function () {{
          var root = document.querySelector('[data-composition-id="trans"]');
          root.querySelectorAll("[data-torn]").forEach(function (el, i) {{
            var w = el.offsetWidth || 2640, h = el.offsetHeight || 1760, amp = 26, pts = [], s = 1979 + i * 7;
            function r() {{ s = (s * 16807) % 2147483647; return s / 2147483647; }}
            for (var k = 0; k <= 60; k++) pts.push([r() * amp, k / 60 * h]);
            for (var k = 60; k >= 0; k--) pts.push([w - r() * amp, k / 60 * h]);
            el.style.clipPath = "polygon(" + pts.map(function (p) {{ return p[0].toFixed(1) + "px " + p[1].toFixed(1) + "px"; }}).join(",") + ")";
          }});
          gsap.set(root.querySelectorAll(".ov"), {{ x: 3000 }});
          const tl = gsap.timeline({{ paused: true }});
          {tj}
          window.__timelines["trans"] = tl;
        }})();
      </script>
    </template>
  </body>
</html>
"""
    (V / "compositions" / "trans.html").write_text(trans, encoding="utf-8")
    cues.sort(key=lambda c: c["t"])
    (EP / "audio").mkdir(exist_ok=True)
    (EP / "audio" / "cues.json").write_text(json.dumps(cues, indent=1, ensure_ascii=False) + "\n")
    print(f"index.html + {len(TIMING['escenas'])} escenas; {len(cues)} cues SFX; total {TOTAL}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())

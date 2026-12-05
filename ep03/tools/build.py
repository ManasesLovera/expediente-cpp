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
TRANS = {1: ("carpeta", "C++11"), 2: ("recorte", "Escribir menos"), 3: ("hoja", ""), 4: ("sello", "Mover"),
         5: ("recorte", "Sin delete"), 6: ("hoja", ""), 7: ("sello", "Biblioteca"), 8: ("carpeta", "C++14"),
         9: ("recorte", "Antes y después")}
CODE = EP / "code"
KW = {"int", "double", "long", "char", "bool", "void", "return", "if", "for", "while", "switch", "class", "struct",
      "public", "private", "virtual", "const", "new", "delete", "template", "typename", "try", "catch", "throw",
      "namespace", "using", "#include"}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def resaltar(linea: str) -> str:
    """Resaltado mínimo: palabras clave, comentarios // y números. El texto visible no cambia."""
    code, _, com = linea.partition("//")
    toks = re.split(r"(#include|[A-Za-z_]\w*|\d+(?:\.\d+)?)", code)
    out = []
    for tk in toks:
        if tk in KW:
            out.append(f'<span class="k">{esc(tk)}</span>')
        elif re.fullmatch(r"\d+(?:\.\d+)?", tk or "x"):
            out.append(f'<span class="n">{tk}</span>')
        else:
            out.append(esc(tk))
    if _ or com:
        out.append(f'<span class="c">{esc("//" + com)}</span>')
    return "".join(out)


def codigo(m) -> str:
    """<div class="code" data-src="f.cpp" data-mark="L:id[:color],..."></div> -> contenido del archivo compilado."""
    cls, src, attrs = m.group(1), m.group(2), m.group(3)
    lineas = (CODE / src).read_text(encoding="utf-8").rstrip("\n").split("\n")
    marcas = {}
    mk = re.search(r'data-mark="([^"]*)"', attrs)
    for item in (mk.group(1).split(",") if mk else []):
        partes = item.split(":")
        marcas[int(partes[0])] = (partes[1], partes[2] if len(partes) > 2 else "")
    rg = re.search(r'data-range="(\d+)-(\d+)"', attrs)
    r0, r1 = (int(rg.group(1)), int(rg.group(2))) if rg else (1, len(lineas))
    html = []
    for i, l in enumerate(lineas, 1):
        if not r0 <= i <= r1:
            continue
        h = resaltar(l)
        if i in marcas:
            ident, color = marcas[i]
            sangria = len(l) - len(l.lstrip(" "))
            h = " " * sangria + f'<span class="hl {color}" id="{ident}"><span class="mk"></span>{resaltar(l.lstrip(" "))}</span>'
        html.append(h)
    return f'<div class="{cls}" data-src="{src}"{attrs}>' + "\n".join(html) + "</div>"


def salida(m) -> str:
    """<div class="... log" data-log="x.log" data-lines="a-b"></div> -> líneas reales de code/salidas/x.log."""
    cls, src, a, b, attrs = m.group(1), m.group(2), int(m.group(3)), int(m.group(4)), m.group(5)
    lineas = (CODE / "salidas" / src).read_text(encoding="utf-8").split("\n")[a - 1:b]
    return f'<div class="{cls}" data-log="{src}" data-lines="{a}-{b}"{attrs}>' + "\n".join(esc(l) for l in lineas) + "</div>"


def inyectar(raw: str) -> str:
    raw = re.sub(r'<div class="([^"]*\bcode\b[^"]*)" data-src="([^"]+)"([^>]*)></div>', codigo, raw)
    return re.sub(r'<div class="([^"]*\blog\b[^"]*)" data-log="([^"]+)" data-lines="(\d+)-(\d+)"([^>]*)></div>', salida, raw)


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
    raw = inyectar(raw)
    m = re.search(r'<script type="text/scene">(.*?)</script>', raw, re.S)
    js = m.group(1)
    body = raw[:m.start()] + raw[m.end():]
    style = "\n".join(re.findall(r"<style>(.*?)</style>", body, re.S))
    body = re.sub(r"<style>.*?</style>", "", body, flags=re.S)
    under, _, over = body.partition("<!--OVER-->")
    return style, under.strip(), over.strip(), js


# Ficha de capítulo: cada cambio de tema abre con una intro narrada (párrafo 1 del guion)
# sobre una carpeta propia, arriba en la mesa; la cámara baja al contenido al terminar la intro.
INTRO = {
    2: ("Por qué C++11", "y qué es el C++ moderno", "C++0x · ISO 2011 · intención antes que mecánica", "¿Qué cambió?"),
    3: ("Escribir menos, decir más", "lo que el compilador ya sabe", "auto · decltype · for de rango · nullptr · enum class · { }", "¿Qué problema resuelve?"),
    4: ("Lambdas", "funciones donde se usan", "[captura] · (parámetros) · { cuerpo }", "¿Qué problema resuelve?"),
    5: ("Mover en vez de copiar", "rvalue references y move semantics", "T&& · constructor de movimiento · std::move", "¿Qué problema resuelve?"),
    6: ("Memoria sin delete", "punteros inteligentes", "unique_ptr · shared_ptr · adiós a auto_ptr", "¿Quién es el dueño?"),
    7: ("Trabajo en compilación", "errores antes de ejecutar", "constexpr · override · final · plantillas variádicas", "¿Qué problema resuelve?"),
    8: ("La biblioteca nueva", "contenedores y concurrencia", "array · unordered_map · thread · mutex · future", "¿Qué problema resuelve?"),
    9: ("C++14", "completa y pule C++11", "lambdas genéricas · make_unique · constexpr · literales", "Tres años después"),
    10: ("Antes y después", "C++03 frente al C++ moderno", "iteradores · NULL · new y delete", "Cierre"),
}
INTRO_CAM = {"x": 960, "y": -1700}
APERTURA = re.compile(r'\s*K\.camSet\(\{ x: 960, y: 540, z: 1\.05 \}\);\s*K\.cam\(tl, 0, \{ x: 960, y: 540, z: 1 \}, 1\.6, \{ sfx: false \}\);')
ROT = re.compile(r'\s*K\.rise\(tl, "rot", 0\.5\);')


def ficha(n: int, cid: str) -> str:
    titulo, sub, piezas, sello = INTRO[n]
    fs = 150 if len(titulo) <= 16 else (118 if len(titulo) <= 24 else 100)
    top = INTRO_CAM["y"] - 420
    return f"""
<div class="layer" data-p="1">
  <div class="o folder shadow" id="{cid}-ifold" style="left:220px;top:{top}px;width:1480px;height:840px;rotate:-.6deg">
    <div class="tab" style="left:60px;width:600px"><span class="typed" id="{cid}-itab">Expediente N.º 03 · Tema {n - 1}</span></div>
    <div style="position:absolute;left:90px;top:96px;width:1300px">
      <div class="mono meta red" id="{cid}-ipre" style="font-size:30px">Ahora vamos a hablar de</div>
      <div class="anton ink" id="{cid}-it1" style="font-size:{fs}px;margin-top:34px;line-height:1.05;width:max-content;max-width:1300px">{esc(titulo)}</div>
      <div class="ul" id="{cid}-iu" style="position:relative;margin-top:14px;width:560px"></div>
      <div class="serif-i ink" id="{cid}-it2" style="font-size:66px;margin-top:30px">{esc(sub)}</div>
      <div class="mono b" id="{cid}-it3" style="font-size:31px;margin-top:30px;letter-spacing:.05em;text-transform:uppercase">{esc(piezas)}</div>
    </div>
  </div>
  <div class="stamp" id="{cid}-isel" style="left:860px;top:{top + 640}px;rotate:-6deg;font-size:58px">{esc(sello)}</div>
</div>
"""


def intro_js(js: str, CI: list, CIE: list) -> str:
    """Sustituye la apertura estándar de la escena por: ficha de capítulo → intro → cámara al contenido."""
    js, k = APERTURA.subn("", js, count=1)
    if not k:
        raise SystemExit("la escena no empieza con la apertura estándar (camSet/cam)")
    js = ROT.sub("", js, count=1)
    js = js.replace('K.line(tl, "thread", 0.2,', 'K.line(tl, "thread", C[0] - 0.3,')
    y, fin = INTRO_CAM["y"], CIE[-1]
    t_sub = CI[1] if len(CI) > 1 else CI[0] + 1.6
    t_pie = CI[2] if len(CI) > 2 else t_sub + 1.4
    return f"""
  K.camSet({{ x: 960, y: {y}, z: 1.05 }});
  K.cam(tl, 0, {{ x: 960, y: {y}, z: 1 }}, 1.8, {{ sfx: false }});
  K.type(tl, "itab", 0.45, {{ cps: 22, gain: 0.4 }});
  K.rise(tl, "ipre", {CI[0] - 0.4:.3f});
  K.rise(tl, "it1", {CI[0] - 0.1:.3f});
  K.line(tl, "iu", {CI[0] + 0.5:.3f});
  K.rise(tl, "it2", {t_sub - 0.1:.3f});
  K.rise(tl, "it3", {t_pie - 0.1:.3f});
  K.slam(tl, "isel", {max(t_pie + 1.2, fin - 1.2):.3f});
  K.cam(tl, {fin + 0.1:.3f}, {{ x: 960, y: 540, z: 1 }}, 1.4);
  K.rise(tl, "rot", {fin + 1.6:.3f});
""" + js


def build_scene(e) -> list:
    n, D = e["n"], e["dur"]
    cid = f"s{n}"
    con_intro = n in INTRO
    clas = [c for c in e["clausulas"] if not (con_intro and c["parrafo"] == 1)]
    intro = [c for c in e["clausulas"] if con_intro and c["parrafo"] == 1]
    C = [c["ini"] for c in clas]
    CE = [c["fin"] for c in clas]
    style, under, over, js = parse_src(n)
    if con_intro:
        under = under + ficha(n, cid)
        js = intro_js(js, [c["ini"] for c in intro], [c["fin"] for c in intro])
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
    <title>Expediente C++ #03 — El renacimiento: nace el C++ moderno</title>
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

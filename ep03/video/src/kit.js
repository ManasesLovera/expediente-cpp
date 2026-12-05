/* Kit "Expediente": cámara 2.5D, entradas de objetos y registro de SFX.
   Reglas de movimiento: entradas expo.out, cámara power2.inOut, salidas power3.in (más cortas).
   En modo headless (Node, build) no toca el DOM: solo registra los cues de sonido. */
function hfKit(sceneId, C, CE, TEXTS) {
  const HEADLESS = typeof document === "undefined";
  const root = HEADLESS ? null : document.querySelector('[data-composition-id="' + sceneId + '"]');
  const SFX = (globalThis.__sfx = globalThis.__sfx || []);
  const P = sceneId + "-";
  const g = HEADLESS ? null : globalThis.gsap;

  function mulberry(seed) {
    return function () {
      seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
      let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function hash(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }

  const $ = (n) => (HEADLESS ? null : root.querySelector("#" + P + n));
  const all = (n) => (HEADLESS ? [] : [root.querySelector("#" + P + n)].filter(Boolean));
  function sfx(name, t, gain, extra) { if (name) SFX.push(Object.assign({ scene: sceneId, name: name, t: +t.toFixed(3), gain: gain == null ? 1 : gain }, extra || {})); }

  /* ---------- preparación (solo DOM, determinista) ---------- */
  if (!HEADLESS) {
    // bordes rasgados
    root.querySelectorAll("[data-torn]").forEach((el) => {
      const sides = el.dataset.torn;
      const w = el.offsetWidth, h = el.offsetHeight;
      const r = mulberry(hash(el.id || sceneId + w + h));
      const amp = parseFloat(el.dataset.amp || "9");
      const pts = [];
      const edge = (n, f) => { for (let i = 0; i <= n; i++) pts.push(f(i / n, r() * amp)); };
      const n = (len) => Math.max(6, Math.round(len / 22));
      edge(n(w), (u, j) => [u * w, sides.includes("t") ? j : 0]);
      edge(n(h), (u, j) => [w - (sides.includes("r") ? j : 0), u * h]);
      edge(n(w), (u, j) => [w - u * w, h - (sides.includes("b") ? j : 0)]);
      edge(n(h), (u, j) => [sides.includes("l") ? j : 0, h - u * h]);
      el.style.clipPath = "polygon(" + pts.map((p) => p[0].toFixed(1) + "px " + p[1].toFixed(1) + "px").join(",") + ")";
    });
    // texto mecanografiado: un span por carácter
    root.querySelectorAll(".typed").forEach((el) => {
      const walk = (node) => {
        [...node.childNodes].forEach((ch) => {
          if (ch.nodeType === 3) {
            const frag = document.createDocumentFragment();
            for (const c of ch.textContent) {
              if (c === " " || c === "\n") { frag.appendChild(document.createTextNode(c)); continue; }
              const s = document.createElement("span"); s.className = "ch"; s.textContent = c; frag.appendChild(s);
            }
            node.replaceChild(frag, ch);
          } else if (ch.nodeType === 1 && !ch.classList.contains("mk")) walk(ch);
        });
      };
      walk(el);
    });
    // longitudes de trazos SVG
    root.querySelectorAll("svg.draw path, svg.draw line, svg.draw polyline, svg.draw circle, svg.draw rect").forEach((p) => {
      const L = Math.ceil(p.getTotalLength ? p.getTotalLength() : 1000) + 2;
      p.style.strokeDasharray = L; p.style.strokeDashoffset = L; p.dataset.len = L;
    });
  }

  /* ---------- cámara 2.5D ---------- */
  const layers = HEADLESS ? [] : [...root.querySelectorAll(".layer")].map((el) => ({ el, p: parseFloat(el.dataset.p || "1") }));
  function camVals(c, p) {
    const z = Math.pow(c.z || 1, p);
    const cx = 960 + (c.x - 960) * p, cy = 540 + (c.y - 540) * p;
    return { x: 960 - cx * z, y: 540 - cy * z, scale: z };
  }
  let camCur = { x: 960, y: 540, z: 1 };
  function camSet(c) { camCur = c; if (!HEADLESS) layers.forEach(({ el, p }) => g.set(el, camVals(c, p))); }
  function cam(tl, t, c, dur, opt) {
    dur = dur || 1.6; opt = opt || {};
    const dist = Math.hypot(c.x - camCur.x, c.y - camCur.y) + Math.abs((c.z || 1) - (camCur.z || 1)) * 900;
    if (opt.sfx !== false && dist > 500) sfx("whoosh", t + dur * 0.25, Math.min(0.5, 0.18 + dist / 6000));
    const from = camCur; camCur = c;
    if (HEADLESS) return;
    layers.forEach(({ el, p }) => tl.fromTo(el, camVals(from, p), Object.assign(camVals(c, p), { duration: dur, ease: "power2.inOut", immediateRender: false }), t));
  }

  /* ---------- entradas (expo.out) ---------- */
  function ini(n, v) { const e = $(n); if (e) g.set(e, v); return e; }
  function drop(tl, n, t, o) {
    o = o || {}; sfx(o.sfx === undefined ? "papel" : o.sfx, t + 0.04, o.gain == null ? 0.8 : o.gain);
    if (HEADLESS) return; const e = ini(n, { opacity: 0 });
    const rot = o.rot == null ? 5 : o.rot;
    tl.fromTo(e, { opacity: 0, y: o.dy == null ? -120 : o.dy, x: o.dx || 0, rotation: rot, scale: o.scale || 1.08 },
      { opacity: 1, y: 0, x: 0, rotation: 0, scale: 1, duration: o.dur || 0.95, ease: "expo.out" }, t);
  }
  function slide(tl, n, t, o) {
    o = o || {}; const d = o.from || "left";
    sfx(o.sfx === undefined ? "papel" : o.sfx, t + 0.05, o.gain == null ? 0.7 : o.gain);
    if (HEADLESS) return; const e = ini(n, { opacity: 0 }); const D = o.dist || 1100;
    const v = { left: { x: -D }, right: { x: D }, top: { y: -D }, bottom: { y: D } }[d];
    tl.fromTo(e, Object.assign({ opacity: 1, rotation: o.rot == null ? (d === "left" ? -6 : 6) : o.rot }, v),
      { opacity: 1, x: 0, y: 0, rotation: 0, duration: o.dur || 1.1, ease: "expo.out" }, t);
  }
  function slam(tl, n, t, o) {
    o = o || {}; sfx(o.sfx === undefined ? "sello" : o.sfx, t + 0.06, o.gain == null ? 0.9 : o.gain);
    if (HEADLESS) return; const e = ini(n, { opacity: 0 });
    tl.fromTo(e, { opacity: 0, scale: o.from || 2.3 }, { opacity: o.op || 0.92, scale: 1, duration: 0.42, ease: "expo.out" }, t);
  }
  function pop(tl, n, t, o) {
    o = o || {}; if (o.sfx) sfx(o.sfx, t, o.gain);
    if (HEADLESS) return; const e = ini(n, { opacity: 0 });
    tl.fromTo(e, { opacity: 0, scale: o.from || 0.86 }, { opacity: 1, scale: 1, duration: o.dur || 0.8, ease: "expo.out" }, t);
  }
  function rise(tl, n, t, o) {
    o = o || {}; if (o.sfx) sfx(o.sfx, t, o.gain);
    if (HEADLESS) return; const e = ini(n, { opacity: 0 });
    tl.fromTo(e, { opacity: 0, y: o.dy == null ? 46 : o.dy }, { opacity: 1, y: 0, duration: o.dur || 0.85, ease: "expo.out" }, t);
  }
  function fade(tl, n, t, o) {
    o = o || {}; if (HEADLESS) return; const e = ini(n, { opacity: 0 });
    tl.fromTo(e, { opacity: 0 }, { opacity: o.op || 1, duration: o.dur || 0.8, ease: "expo.out" }, t);
  }
  function type(tl, n, t, o) {
    o = o || {}; const cps = o.cps || 17;
    const txt = HEADLESS ? (TEXTS[P + n] || "") : $(n).textContent;
    const chars = txt.replace(/\s/g, "").length;
    if (o.sfx !== false) sfx("tecleo", t, o.gain == null ? 0.55 : o.gain, { dur: +(txt.length / cps).toFixed(2) });
    if (HEADLESS) return chars;
    const e = $(n); g.set(e, { opacity: 1 });
    let i = 0; const spans = e.querySelectorAll("span.ch");
    // posición por carácter incluyendo espacios para ritmo natural
    let k = 0;
    for (const c of txt) { if (!/\s/.test(c)) { const s = spans[i++]; if (s) tl.fromTo(s, { opacity: 0 }, { opacity: 1, duration: 0.01, ease: "none" }, t + k / cps); } k++; }
    return chars;
  }
  function mark(tl, n, t, o) {
    o = o || {}; if (HEADLESS) return; const e = $(n); const mk = e.querySelector(".mk") || e;
    tl.fromTo(mk, { scaleX: 0 }, { scaleX: 1, duration: o.dur || 0.55, ease: "expo.out" }, t);
  }
  function line(tl, n, t, o) { // subrayado .ul
    o = o || {}; if (HEADLESS) return; const e = $(n);
    tl.fromTo(e, { scaleX: 0 }, { scaleX: 1, duration: o.dur || 0.6, ease: "expo.out" }, t);
  }
  function draw(tl, n, t, o) {
    o = o || {}; if (o.sfx) sfx(o.sfx, t, o.gain);
    if (HEADLESS) return; const e = $(n); g.set(e, { opacity: 1 });
    const paths = e.querySelectorAll("path, line, polyline, circle, rect");
    const st = o.stagger == null ? 0.12 : o.stagger;
    paths.forEach((p, i) => tl.fromTo(p, { strokeDashoffset: +p.dataset.len }, { strokeDashoffset: 0, duration: o.dur || 0.9, ease: "expo.out" }, t + i * st));
  }
  function tape(tl, n, t, o) {
    o = o || {}; sfx("cinta", t, o.gain == null ? 0.55 : o.gain);
    if (HEADLESS) return; const e = ini(n, { opacity: 0 });
    tl.fromTo(e, { opacity: 0.9, scaleX: 0, transformOrigin: "0% 50%" }, { opacity: 1, scaleX: 1, duration: 0.45, ease: "expo.out" }, t);
  }
  function open(tl, n, t, o) { // tapa de carpeta que se abre (bisagra izquierda)
    o = o || {}; sfx("carpeta", t, o.gain == null ? 0.7 : o.gain);
    if (HEADLESS) return; const e = $(n);
    tl.fromTo(e, { rotationY: 0, opacity: 1 }, { rotationY: -172, duration: o.dur || 1.0, ease: "expo.out", transformPerspective: 2400 }, t);
    tl.fromTo(e, { opacity: 1 }, { opacity: 0, duration: 0.01 }, t + (o.dur || 1.0) * 0.45);
  }
  /* ---------- salidas (power3.in, más cortas) ---------- */
  function out(tl, n, t, o) {
    o = o || {}; if (o.sfx) sfx(o.sfx, t, o.gain);
    if (HEADLESS) return; const e = $(n);
    tl.to(e, { opacity: 0, y: o.dy == null ? -36 : o.dy, x: o.dx || 0, duration: o.dur || 0.35, ease: "power3.in" }, t);
  }
  /* ---------- ambiente ---------- */
  function grain(tl, dur) {
    if (HEADLESS) return; const e = root.querySelector(".grain"); if (!e) return;
    const steps = Math.max(1, Math.floor(dur * 12));
    tl.fromTo(e, { backgroundPosition: "0px 0px" }, { backgroundPosition: steps * 211 + "px " + steps * 157 + "px", duration: dur, ease: "steps(" + steps + ")" }, 0);
  }
  return { $, sfx, cam, camSet, drop, slide, slam, pop, rise, fade, type, mark, line, draw, tape, open, out, grain, C, CE, HEADLESS };
}

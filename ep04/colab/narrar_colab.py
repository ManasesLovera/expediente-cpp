#!/usr/bin/env python3
"""Expediente C++ ep04: narración con Chatterbox Multilingual en GPU (Colab).

Mismo código de generación que ep04/tools/narrar.py, con device="cuda":
voz por defecto (conds.pt), language_id="es", semilla 1979 por oración,
recorte de silencios de borde y 0,30 s entre oraciones.
Lee textos/escNN_pMM.tts.txt (diccionario ya aplicado) y escribe wav/escNN_pMM.wav.
Salta los WAV que ya existen, así que se puede volver a correr si se corta.
"""
import re
import sys
import time
from pathlib import Path

import torch
import torchaudio
from huggingface_hub import snapshot_download
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

REVISION = "5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18"  # la misma que se usó en local
SEED = 1979
PAUSA_ORACION = 0.30
BASE = Path(__file__).resolve().parent
TEXTOS = BASE / "textos"
SALIDA = BASE / "wav"


def oraciones(texto: str) -> list[str]:
    return [o for o in re.split(r"(?<=[.?!:])\s+", texto.strip()) if o]


def recortar(wav, sr: int, umbral_db: float = -40.0, margen_s: float = 0.04):
    x = wav[0]
    ventana = int(sr * 0.01)
    n = x.shape[0] // ventana
    rms = x[: n * ventana].reshape(n, ventana).pow(2).mean(1).sqrt()
    voz = (20 * torch.log10(rms + 1e-9) > umbral_db).nonzero().flatten()
    if voz.numel() == 0:
        return wav
    m = int(sr * margen_s)
    return wav[:, max(0, voz[0].item() * ventana - m):min(x.shape[0], (voz[-1].item() + 1) * ventana + m)]


def main() -> int:
    if not torch.cuda.is_available():
        print("ERROR: no hay GPU. En Colab: Entorno de ejecución > Cambiar tipo > GPU T4.")
        return 1
    SALIDA.mkdir(exist_ok=True)
    ckpt = snapshot_download(
        repo_id="ResembleAI/chatterbox", repo_type="model", revision=REVISION,
        allow_patterns=["ve.pt", "t3_mtl23ls_v2.safetensors", "s3gen.pt",
                        "grapheme_mtl_merged_expanded_v1.json", "conds.pt", "Cangjie5_TC.json"])
    m = ChatterboxMultilingualTTS.from_local(ckpt, "cuda")
    archivos = sorted(TEXTOS.glob("esc*_p*.tts.txt"))
    for i, txt in enumerate(archivos, 1):
        destino = SALIDA / txt.name.replace(".tts.txt", ".wav")
        if destino.exists():
            print(f"[{i}/{len(archivos)}] ya existe {destino.name}", flush=True)
            continue
        t0 = time.time()
        trozos = []
        for o in oraciones(txt.read_text(encoding="utf-8")):
            torch.manual_seed(SEED)
            wav = m.generate(o, language_id="es").cpu()
            trozos += [recortar(wav, m.sr), torch.zeros(1, int(m.sr * PAUSA_ORACION))]
        audio = torch.cat(trozos[:-1], dim=1)
        torchaudio.save(str(destino), audio, m.sr)
        print(f"[{i}/{len(archivos)}] OK {destino.name} {audio.shape[1] / m.sr:.2f}s "
              f"en {time.time() - t0:.0f}s", flush=True)
    print("LISTO")
    return 0


if __name__ == "__main__":
    sys.exit(main())

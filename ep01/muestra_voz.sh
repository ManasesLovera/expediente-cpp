#!/usr/bin/env bash
# Expediente C++ #01 — muestra de voz (Checkpoint 1)
# Usa tu instalación existente: ~/AI/ZONOS3-Mini (binarios ggml ya compilados y gguf/ ya descargados).
# Parámetros tomados de servers/ggml/README.md y docs/api.md de esa misma instalación.
set -euo pipefail

ZDIR="$HOME/AI/ZONOS3-Mini/servers/ggml"
OUT="$HOME/Videos/Expediente CPP/ep01/voz"
mkdir -p "$OUT"
cd "$ZDIR"

# 1) Servidor local en CPU con las voces por defecto (Ximena = default_43e790fc116fd62a)
./build/zonos3-server gguf/backbone-ptq.gguf --cpu \
  --tts-default-voices-dir ../../assets/default_voices --port 1919 > "$OUT/server.log" 2>&1 &
SRV=$!
trap 'kill $SRV 2>/dev/null' EXIT
until curl -s -o /dev/null http://127.0.0.1:1919/v2/capabilities; do sleep 1; done

gen () {  # $1 = archivo, $2 = texto ya pasado por el diccionario
  curl -s http://127.0.0.1:1919/v2/generate -H 'Content-Type: application/json' -d "$(python3 -c '
import json,sys
print(json.dumps({"text": sys.argv[1], "language": "es", "stream": False, "format": "wav",
                  "seed": 1979, "speaker_embedding_id": "default_43e790fc116fd62a"}))' "$2")" \
  -D "$OUT/$1.headers" -o "$OUT/$1.wav"
  echo "OK $OUT/$1.wav"
}

# 2) Muestra del diccionario de pronunciación
gen muestra_diccionario "En mil novecientos setenta y nueve, Biárne Stróvstrup empezó ci uiz clásses, inspirado en Símula. Luego llegaron ce más más y ce front. be ce pe ele quedó atrás, y hoy hablamos de ce más más veinte, estándar vector y si méik."

# 3) Muestra del hook (escena 1)
gen esc01_hook "Imagina que tienes que elegir. Un lenguaje que te deja organizar las ideas con claridad, pero que es lento. U otro que vuela, pero que te obliga a escribir código difícil de mantener. En mil novecientos setenta y nueve, un joven investigador se negó a elegir. Este es el expediente de ce más más."

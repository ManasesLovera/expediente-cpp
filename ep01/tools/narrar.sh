#!/usr/bin/env bash
# Arranca zonos3-server (CPU, 4 hilos) y narra el guion. Args opcionales: escenas, p. ej. "3" o "3.2".
set -euo pipefail
ZDIR="$HOME/AI/ZONOS3-Mini/servers/ggml"
EP="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
mkdir -p "$EP/voz"
# Backbone: GGML_DEFAULT_N_THREADS = 4 (ggml/include/ggml.h). Decodificador y encoder: variables de entorno.
export ZAC_THREADS=4 SPK_THREADS=4
cd "$ZDIR"
./build/zonos3-server gguf/backbone-ptq.gguf --cpu \
  --tts-default-voices-dir ../../assets/default_voices --port 1919 > "$EP/voz/server.log" 2>&1 &
SRV=$!
trap 'kill $SRV 2>/dev/null' EXIT
until curl -s -o /dev/null http://127.0.0.1:1919/v2/capabilities; do sleep 1; done
python3 "$EP/tools/narrar.py" "$@"

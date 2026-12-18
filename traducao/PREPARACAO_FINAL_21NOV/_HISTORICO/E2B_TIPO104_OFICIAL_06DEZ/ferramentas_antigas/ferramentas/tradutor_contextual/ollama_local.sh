#!/usr/bin/env bash
# Servidor Ollama local, isolado dentro do projeto (sem sudo, sem systemd, sem ~/.ollama).
#   ollama_local.sh iniciar | parar | estado | baixar MODELO | modelos | remover MODELO
# Variáveis: OREIMO_OLLAMA_DIR (padrão: <projeto>/build/ollama), OLLAMA_HOST (padrão 127.0.0.1:11434),
#   OLLAMA_FLASH_ATTENTION (padrão 1) e OLLAMA_KV_CACHE_TYPE (padrão q8_0; f16 = sem quantização) — só neste servidor local
#   (medido em 06/11: 7,9 s/fala contra 8,9 s, sem mudança de sentido nas saídas; README §Desempenho)
#   LLAMA_ARG_CACHE_RAM (padrão 0 = sem cache de prompt na RAM; o llama-server usaria até 8192 MiB) e
#   LLAMA_ARG_CTX_CHECKPOINTS (padrão 1; o llama-server guardaria até 32 × ~131 MiB para o Gemma 3):
#   caches de reaproveitamento de prompt, inúteis aqui (cada fala tem contexto diferente) e que enchiam a RAM/swap
set -euo pipefail
AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJ="$(cd "$AQUI/../.." && pwd)"
DIR="${OREIMO_OLLAMA_DIR:-$PROJ/build/ollama}"
BIN="$DIR/bin/ollama"
export OLLAMA_MODELS="$DIR/models"
export OLLAMA_HOST="${OLLAMA_HOST:-127.0.0.1:11434}"
export HOME_OLLAMA="$DIR/home"      # chaves do ollama ficam aqui, não em ~/.ollama
PID="$DIR/serve.pid"; LOG="$DIR/serve.log"

[ -x "$BIN" ] || { echo "Ollama não encontrado em $BIN (ver README, seção Instalação)" >&2; exit 2; }
mkdir -p "$OLLAMA_MODELS" "$HOME_OLLAMA"

vivo() { [ -f "$PID" ] && kill -0 "$(cat "$PID")" 2>/dev/null; }

case "${1:-estado}" in
  iniciar)
    if vivo; then echo "já em execução (pid $(cat "$PID"), $OLLAMA_HOST)"; exit 0; fi
    HOME="$HOME_OLLAMA" OLLAMA_KEEP_ALIVE="${OLLAMA_KEEP_ALIVE:-10m}" OLLAMA_MAX_LOADED_MODELS="${OLLAMA_MAX_LOADED_MODELS:-1}" \
      OLLAMA_FLASH_ATTENTION="${OLLAMA_FLASH_ATTENTION:-1}" OLLAMA_KV_CACHE_TYPE="${OLLAMA_KV_CACHE_TYPE:-q8_0}" \
      LLAMA_ARG_CACHE_RAM="${LLAMA_ARG_CACHE_RAM:-0}" LLAMA_ARG_CTX_CHECKPOINTS="${LLAMA_ARG_CTX_CHECKPOINTS:-1}" \
      setsid "$BIN" serve >>"$LOG" 2>&1 < /dev/null &
    echo $! > "$PID"
    for _ in $(seq 1 60); do
      if curl -sf "http://$OLLAMA_HOST/api/version" >/dev/null; then
        echo "iniciado (pid $(cat "$PID"), http://$OLLAMA_HOST, modelos em $OLLAMA_MODELS)"; exit 0; fi
      sleep 0.5
    done
    echo "servidor não respondeu; ver $LOG" >&2; exit 1 ;;
  parar)
    if vivo; then kill "$(cat "$PID")"; rm -f "$PID"; echo "parado"; else echo "não estava em execução"; rm -f "$PID"; fi ;;
  estado)
    if vivo && curl -sf "http://$OLLAMA_HOST/api/version"; then echo; echo "em execução (pid $(cat "$PID"))";
    else echo "parado"; fi ;;
  baixar)  HOME="$HOME_OLLAMA" "$BIN" pull "${2:?modelo}" ;;
  modelos) HOME="$HOME_OLLAMA" "$BIN" list ;;
  remover) HOME="$HOME_OLLAMA" "$BIN" rm "${2:?modelo}" ;;
  *) echo "uso: $0 iniciar|parar|estado|baixar MODELO|modelos|remover MODELO" >&2; exit 2 ;;
esac

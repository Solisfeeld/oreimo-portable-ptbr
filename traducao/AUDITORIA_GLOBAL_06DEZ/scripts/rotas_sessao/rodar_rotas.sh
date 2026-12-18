#!/bin/bash
# Uso: rodar_rotas.sh ISO SLOT PREFIXO_SESSAO PLANO1.json [PLANO2.json ...]   (SLOT 0 = Novo jogo)
# Para cada plano: sessão nova testes/visuais/etapaE_08dez/<PREFIXO>_<nome do plano>/ → PPSSPP isolado (servidor_comandos) →
# carregar save No. SLOT → piloto (para sozinho no título, parar_titulo) → captura → quit. Um PPSSPP por vez (trava do lançador).
cd /home/mike/Documentos/Oreimo
ISO=$1; SLOT=$2; PRE=$3; shift 3
for P in "$@"; do
  N=$(basename "$P" .json)
  S=testes/visuais/etapaE_08dez/${PRE}_${N}
  mkdir -p "$S"; cp "$P" "$S/"
  ferramentas/ppsspp/rodar_ppsspp.sh "$ISO" ferramentas/ppsspp/cenarios/servidor_comandos.py "$S" > "$S/rodar.log" 2>&1 &
  PID=$!
  if [ "$SLOT" = 0 ]; then bash traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao/novo_jogo.sh "$S" > "$S/carregar.out" 2>&1; else bash traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao/carregar_slot.sh "$S" "$SLOT" > "$S/carregar.out" 2>&1; fi
  echo "$(date +%T) $N carregado: $(tail -1 "$S/carregar.out")"
  python3 ferramentas/ppsspp/cmd.py "$S" "piloto $S/$N.json" --prazo 3600 > "$S/piloto.out" 2>&1
  echo "$(date +%T) $N piloto: $(tail -1 "$S/piloto.out" | cut -c1-300)"
  python3 ferramentas/ppsspp/cmd.py "$S" "wait 2" "shot final" "quit" --prazo 60 > /dev/null 2>&1
  for k in $(seq 1 30); do kill -0 $PID 2>/dev/null || break; timeout 2 tail -f /dev/null; done
  if kill -0 $PID 2>/dev/null; then   # PPSSPP isolado travado (ex. fim de vídeo, s84): encerra só o emulador do sandbox
    echo "$(date +%T) $N PPSSPP não saiu com quit; encerrando o emulador isolado" ; pkill -f "PPSSPPSDL --windowed /home/mike/Documentos/Oreimo/build/iso_teste/" ; sleep 5
  fi
  wait $PID
  echo "$(date +%T) $N fim: $(tail -1 "$S/rodar.log")"
done

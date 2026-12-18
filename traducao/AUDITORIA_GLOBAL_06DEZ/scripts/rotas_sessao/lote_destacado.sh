#!/bin/bash
# Uso: lote_destacado.sh LOG COMANDO [ARGS...]      (09/12/2026; v2 13/12: registro do SID + guarda de horário)
# Roda COMANDO (ex.: bash .../d1_lote.sh ...) numa sessão própria (setsid), sem depender do terminal nem da sessão do Claude,
# segurando SÓ enquanto ele roda um inibidor do logind "handle-lid-switch:idle" (modo block):
#  - fechar a tampa NÃO suspende (o logind sempre respeita esse inibidor de baixo nível, mesmo com LidSwitchIgnoreInhibited=yes);
#  - a tela pode apagar/bloquear normalmente; suspensão manual, desligamento e a ação de bateria crítica NÃO são bloqueados
#    (não há inibidor "sleep"/"shutdown");
#  - o inibidor some sozinho quando o COMANDO termina (ou é morto); nenhuma configuração do sistema é alterada.
# v2 (13/12, pedido do Mike "reta final, limite de horário"):
#  - o líder da sessão (systemd-inhibit, via exec) grava o próprio PID (= SID do lote) em BASE/lotes_registro.tsv: o guarda e o Claude
#    identificam o lote pelo SID, nunca por `pgrep -f` (que casava com o próprio vigia em 13/12);
#  - recusa lançar entre 00h45 e 07h00 (regra permanente: encerrar até 01h00, limite 01h05; nada recomeça de manhã sozinho);
#    OREIMO_FORA_HORARIO=1 só com autorização explícita do Mike;
#  - garante o guarda_lotes.py ativo (um por BASE): horário, fila FILA_LOTES.tsv, eventos EVENTOS_LOTES.log.
# Conferir: systemd-inhibit --list | grep Oreimo     Parar com segurança: touch testes/visuais/etapaE_08dez/PARAR_LOTE
# Backup da v1: traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/lote_destacado_v1_13dez.sh
cd /home/mike/Documentos/Oreimo || exit 1
LOG=$1; shift
[ -n "$LOG" ] && [ $# -gt 0 ] || { echo "uso: $0 LOG COMANDO [ARGS...]"; exit 2; }
BASE=${OREIMO_GUARDA_BASE:-testes/visuais/etapaE_08dez}
S=traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao
OFF=${OREIMO_RELOGIO_OFFSET:-0}
HM=$(date -d "@$(( $(date +%s) + ${OFF%.*} ))" +%H%M)
if [ "$HM" -ge 0045 ] && [ "$HM" -lt 0700 ] && [ "${OREIMO_FORA_HORARIO:-0}" != 1 ]; then
  echo "RECUSADO: $HM está no horário de descanso (00h45–07h00); nada foi lançado"; exit 3
fi
mkdir -p "$BASE"
PIDF=$(mktemp "$BASE/.sid_XXXXXX")
setsid -f bash -c 'echo $$ > "$0"; exec systemd-inhibit --what=handle-lid-switch:idle --mode=block --who="Oreimo (lote PPSSPP isolado)" --why="partidas automáticas em andamento" "$@"' \
  "$PIDF" "$@" > "$LOG" 2>&1 < /dev/null
for _ in 1 2 3 4 5 6 7 8 9 10; do [ -s "$PIDF" ] && break; sleep 0.3; done
SID=$(cat "$PIDF" 2>/dev/null); rm -f "$PIDF"
[ -n "$SID" ] || { echo "ERRO: SID do lote não obtido"; exit 4; }
printf '%s\t%s\t%s\n' "$(date '+%d/%m %H:%M:%S')" "$SID" "$LOG" >> "$BASE/lotes_registro.tsv"
sleep 1
echo "lançado em segundo plano: log $LOG (SID $SID)"
systemd-inhibit --list | grep -i oreimo
if [ "${OREIMO_SEM_GUARDA:-0}" != 1 ]; then
  G=$(cat "$BASE/GUARDA.pid" 2>/dev/null | head -1)
  # v2.1 (13/12 noite): pid velho (guarda morto) — sem /proc/PID o awk não lia linha nenhuma e saía 0 ("ativo"); agora só conta
  # como ativo se a linha de comando existir e o 2º argumento for o guarda_lotes.py
  if [ -n "$G" ] && [ -r /proc/$G/cmdline ] && tr '\0' ' ' < /proc/$G/cmdline 2>/dev/null | awk '$2 ~ /guarda_lotes\.py$/ {ok=1} END {exit !ok}'; then
    echo "guarda ativo (pid $G)"
  else
    setsid -f python3 $S/guarda_lotes.py $( [ "$BASE" != testes/visuais/etapaE_08dez ] && echo "--base=$BASE" ) \
      $( [ "$OFF" != 0 ] && echo "--relogio-offset=$OFF" ) ${OREIMO_GUARDA_ARGS:-} > /dev/null 2>&1 < /dev/null
    sleep 1; echo "guarda iniciado (pid $(cat "$BASE/GUARDA.pid" 2>/dev/null))"
  fi
fi

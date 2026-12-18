#!/bin/bash
# Validação do guarda_lotes.py + lote_destacado.sh v2 (13/12/2026; pedido do Mike "reta final", §3) com LOTES SIMULADOS numa pasta
# de teste própria (nada de PPSSPP, cartão ou lote real; o guarda em modo teste não copia o cartão nem procura processos do projeto).
# Cenários: A conclusão normal + fila; B falha (sai sem marca); C processos mortos de fora (kill -9); D sem progresso (emulador
# travado); E limite de horário (PARAR_LOTE no preparo e encerramento da partida em andamento); F previsão (não começa partida que
# passaria do horário); G independência da sessão do Claude; H recusa de lançamento no horário de descanso; I (13/12 noite) GUARDA.pid
# velho de um guarda morto (kill): o lote_destacado tem de iniciar um guarda novo (defeito real da v2, corrigido na v2.1);
# J (14/12) estimativa de lote que atravessa a meia-noite (testes/teste_guarda_meia_noite.py).
# Uso: bash testes/teste_guarda_lotes.sh   → resumo OK/FALHOU por cenário; resultado completo em testes/teste_guarda_lotes_resultado.txt
cd /home/mike/Documentos/Oreimo || exit 1
T=testes/visuais/_teste_guarda_tmp; rm -rf "$T"; mkdir -p "$T/fake"
L=traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao/lote_destacado.sh
OUT=testes/teste_guarda_lotes_resultado.txt; : > $OUT
cat > "$T/fake/d1_lote.sh" <<'EOF'
#!/bin/bash
# lote simulado: mesmas linhas de log do d1_lote.sh; FAKE_SEG por partida; FAKE_MODO normal|falha|trava
B=$OREIMO_GUARDA_BASE; OFF=${OREIMO_RELOGIO_OFFSET:-0}; shift 3
hora() { date -d "@$(( $(date +%s) + ${OFF%.*} ))" +%T; }
for p in "$@"; do n=$(basename "$p" .json)
  [ -f "$B/PARAR_LOTE" ] && { echo "$(hora) PARAR_LOTE: lote interrompido antes de $n"; exit 0; }
  echo "$(hora) $n novo jogo: OK"; mkdir -p "$B/s_fake"
  for i in $(seq "${FAKE_SEG:-3}"); do sleep 1; [ "${FAKE_MODO:-normal}" = trava ] || echo "$i" >> "$B/s_fake/piloto_log.tsv"; done
  [ "${FAKE_MODO:-normal}" = falha ] && exit 1
  echo "$(hora) $n checkpoint build/fake"
done
echo "LOTE FAKE TERMINOU"
EOF
for k in 1 2 3; do echo "{\"cenas_esperadas\": [$(seq -s, 1 40)]}" > "$T/fake/p$k.json"; done
FK="bash $T/fake/d1_lote.sh ISO PREF TXT $T/fake/p1.json $T/fake/p2.json"
espera() { for _ in $(seq ${2:-60}); do grep -q "$1" "$T/EVENTOS_LOTES.log" 2>/dev/null && return 0; sleep 1; done; return 1; }
guarda_parou() { for _ in $(seq ${1:-30}); do [ -f "$T/GUARDA.pid" ] || return 0; sleep 1; done; return 1; }
res() { echo "$1: $2" | tee -a $OUT; }
limpa() { guarda_parou 40; cat "$T/EVENTOS_LOTES.log" >> $OUT 2>/dev/null; echo "----" >> $OUT; rm -f "$T"/EVENTOS_LOTES.log "$T"/PARAR_LOTE "$T"/FILA_LOTES.tsv "$T"/lotes_registro.tsv "$T"/ENCERRAMENTO_*.md "$T"/*.log; rm -rf "$T/s_fake"; }
export OREIMO_GUARDA_BASE=$T OREIMO_GUARDA_ARGS="--intervalo=2 --sem-progresso=8"

# A — normal, com o 2º lote vindo da fila; o guarda é iniciado pelo lote_destacado
printf '%s\t%s\n' "$T/lA2.log" "FAKE_SEG=2 $FK" > "$T/FILA_LOTES.tsv"
FAKE_SEG=2 bash $L "$T/lA1.log" bash -c "$FK" > /dev/null
espera "LOTE_FIM.*lA1.*com marca" 40 && espera "LANÇADO da fila: $T/lA2.log" 20 && espera "LOTE_FIM.*lA2.*com marca" 40 \
  && espera "FIM_DO_DIA: lotes concluídos" 20 && res A OK || res A FALHOU; limpa

# B — falha: o lote sai com erro, sem marca de fim
FAKE_MODO=falha FAKE_SEG=2 bash $L "$T/lB.log" bash -c "$FK" > /dev/null
espera "LOTE_FIM.*lB.*SEM marca" 40 && espera "FIM_DO_DIA" 20 && res B OK || res B FALHOU; limpa

# C — processos mortos de fora (kill -9 na sessão inteira = ausência inesperada de processos, inclusive do líder)
FAKE_SEG=60 bash $L "$T/lC.log" bash -c "$FK" > /dev/null; sleep 4
SID=$(tail -1 "$T/lotes_registro.tsv" | cut -f2); pkill -9 -s "$SID"
espera "LOTE_FIM sid $SID.*SEM marca" 20 && res C OK || res C FALHOU; limpa

# D — sem progresso (logs parados: emulador travado); o lote continua vivo e o guarda avisa uma vez
FAKE_MODO=trava FAKE_SEG=25 bash $L "$T/lD.log" bash -c "FAKE_MODO=trava FAKE_SEG=25 $FK" > /dev/null
espera "SEM_PROGRESSO" 25 && res D OK || res D FALHOU
SID=$(tail -1 "$T/lotes_registro.tsv" | cut -f2); pkill -9 -s "$SID"; limpa

# E — horário: relógio do guarda em 00:44:50; preparo 00:45:00 (PARAR_LOTE), encerramento 00:45:20, limite 00:45:40; partida longa
OFF=$(( $(date -d "tomorrow 00:44:50" +%s) - $(date +%s) ))
OREIMO_RELOGIO_OFFSET=$OFF OREIMO_GUARDA_ARGS="--intervalo=2 --horarios=00:45:00,00:45:20,00:45:40" FAKE_SEG=300 \
  bash $L "$T/lE.log" bash -c "$FK" > /dev/null
espera "PARAR_LOTE criado" 30 && espera "ENCERRANDO sessão" 40 && espera "FIM_DO_DIA: limite de horário" 30 \
  && SID=$(tail -1 "$T/lotes_registro.tsv" | cut -f2) && [ -z "$(ps -s "$SID" -o pid= 2>/dev/null)" ] \
  && ! systemd-inhibit --list --no-legend 2>/dev/null | grep -qw "$SID" && res E "OK (sessão $SID e inibidor liberados)" || res E FALHOU; limpa

# F — previsão: 00:20, a próxima partida (40 cenas ≈ 28 min) passaria de 01:00 → PARAR_LOTE antes dela; o lote termina sozinho
OFF=$(( $(date -d "tomorrow 00:20:00" +%s) - $(date +%s) ))
OREIMO_RELOGIO_OFFSET=$OFF FAKE_SEG=6 bash $L "$T/lF.log" bash -c "$FK" > /dev/null
espera "PARAR_LOTE criado: a próxima partida" 20 && espera "LOTE_FIM.*lF.*PARAR_LOTE: lote interrompido antes de p2" 30 \
  && res F OK || res F FALHOU; limpa

# G — independência: o guarda roda numa sessão própria (não é filho desta shell; sobrevive ao fim da sessão do Claude/cota)
FAKE_SEG=8 bash $L "$T/lG.log" bash -c "$FK" > /dev/null; sleep 2
G=$(cat "$T/GUARDA.pid"); GS=$(awk '{print $6}' /proc/$G/stat); MS=$(awk '{print $6}' /proc/$$/stat)
[ "$GS" = "$G" ] && [ "$GS" != "$MS" ] && res G "OK (guarda pid $G líder da própria sessão; esta shell na sessão $MS)" || res G FALHOU
espera "FIM_DO_DIA" 40; limpa

# H — recusa no horário de descanso (00:50)
OFF=$(( $(date -d "tomorrow 00:50:00" +%s) - $(date +%s) ))
OREIMO_RELOGIO_OFFSET=$OFF bash $L "$T/lH.log" bash -c "$FK" | grep -q RECUSADO && [ ! -s "$T/lotes_registro.tsv" ] \
  && res H OK || res H FALHOU
# I — GUARDA.pid velho (guarda morto sem apagar o arquivo, como num kill): o lote_destacado tem de iniciar um guarda novo
bash -c 'exit 0' & MORTO=$!; wait $MORTO; echo "$MORTO" > "$T/GUARDA.pid"
SAIDA=$(FAKE_SEG=3 bash $L "$T/lI.log" bash -c "$FK"); sleep 2
NOVO=$(cat "$T/GUARDA.pid" 2>/dev/null)
echo "$SAIDA" | grep -q "guarda iniciado" && [ -n "$NOVO" ] && [ "$NOVO" != "$MORTO" ] && [ -r /proc/$NOVO/cmdline ] \
  && espera "LOTE_FIM.*lI.*com marca" 40 && res I "OK (pid velho $MORTO → guarda novo $NOVO)" || res I FALHOU
espera "FIM_DO_DIA" 40; limpa
# J (14/12) — estimativa de lote que atravessa a meia-noite (só a função; sem processos): defeito real de 14/12 00h00
RJ=$(python3 testes/teste_guarda_meia_noite.py); echo "$RJ" >> $OUT; echo "$RJ" | grep -q "^J: OK" && echo "$RJ" || res J FALHOU
rm -rf "$T"

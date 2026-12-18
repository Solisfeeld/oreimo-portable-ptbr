#!/bin/bash
# Uso: lote_destacado.sh LOG COMANDO [ARGS...]      (09/12/2026)
# Roda COMANDO (ex.: bash .../d1_lote.sh ...) numa sessão própria (setsid), sem depender do terminal nem da sessão do Claude,
# segurando SÓ enquanto ele roda um inibidor do logind "handle-lid-switch:idle" (modo block):
#  - fechar a tampa NÃO suspende (o logind sempre respeita esse inibidor de baixo nível, mesmo com LidSwitchIgnoreInhibited=yes);
#  - a tela pode apagar/bloquear normalmente; suspensão manual, desligamento e a ação de bateria crítica NÃO são bloqueados
#    (não há inibidor "sleep"/"shutdown");
#  - o inibidor some sozinho quando o COMANDO termina (ou é morto); nenhuma configuração do sistema é alterada.
# Conferir: systemd-inhibit --list | grep Oreimo     Parar com segurança: touch testes/visuais/etapaE_08dez/PARAR_LOTE
cd /home/mike/Documentos/Oreimo || exit 1
LOG=$1; shift
[ -n "$LOG" ] && [ $# -gt 0 ] || { echo "uso: $0 LOG COMANDO [ARGS...]"; exit 2; }
setsid -f systemd-inhibit --what=handle-lid-switch:idle --mode=block --who="Oreimo (lote PPSSPP isolado)" \
  --why="partidas automáticas em andamento" "$@" > "$LOG" 2>&1 < /dev/null
sleep 1
echo "lançado em segundo plano: log $LOG"
systemd-inhibit --list | grep -i oreimo

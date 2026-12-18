#!/bin/bash
# Uso: cadeia_cobertura_12dez.sh PREFIXO_D2 PREFIXO_MANAMI PREFIXO_D1 [PLANO_D2.json ...]   (12/12/2026, pedido de 12/12 itens A/B)
# Encadeia, num só lote destacado (lote_destacado.sh), as partidas de cobertura por fala:
#   1) lote do D2 (d1_lote.sh com DISCO=2) com os planos dados (padrão: todos os cob_d2_*.json);
#   2) passe do _JDAI_0003A (Manami) com SUF (padrão _rapido): depois do cob_d2_05 (Manami com óculos, sis[5]=0) = variante 1;
#   3) lote do D1 (cob_d1_*.json, save periódico).
# PARAR_LOTE em testes/visuais/etapaE_08dez interrompe entre partidas e encerra a cadeia.
cd /home/mike/Documentos/Oreimo || exit 1
S=traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao; P=traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/planos_piloto
PRE2=$1; PREM=$2; PRE1=$3; shift 3
[ -n "$PRE1" ] || { echo "uso: $0 PREFIXO_D2 PREFIXO_MANAMI PREFIXO_D1 [PLANOS_D2...]"; exit 2; }
PL2=("$@"); [ ${#PL2[@]} -gt 0 ] || PL2=($P/cob_d2_*.json)
D2=$(realpath build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso); D1=$(realpath build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso)
PARAR=testes/visuais/etapaE_08dez/PARAR_LOTE
echo "$(date +%T) CADEIA: etapa 1 — lote de cobertura do D2 (${#PL2[@]} partidas)"
DISCO=2 bash $S/d1_lote.sh "$D2" "$PRE2" "Novo jogo (cartão do D2 = depois do s112/s113/s115); partida de cobertura por fala" "${PL2[@]}"
echo "$(date +%T) CADEIA: etapa 1 terminou (código $?)"
[ -f $PARAR ] && { echo "$(date +%T) CADEIA: PARAR_LOTE; fim"; exit 0; }
echo "$(date +%T) CADEIA: etapa 2 — _JDAI_0003A (Manami), SUF=${SUF:-_rapido}"
SUF=${SUF:-_rapido} bash $S/d2_jdai.sh "$D2" "$PREM" 3 3
echo "$(date +%T) CADEIA: etapa 2 terminou (código $?)"
[ -f $PARAR ] && { echo "$(date +%T) CADEIA: PARAR_LOTE; fim"; exit 0; }
echo "$(date +%T) CADEIA: etapa 3 — lote de cobertura do D1 (11 partidas, save periódico)"
bash $S/d1_lote.sh "$D1" "$PRE1" "Novo jogo (cartão do D1 = arv_d1_39); partida de cobertura por fala" $P/cob_d1_*.json
echo "$(date +%T) CADEIA: etapa 3 terminou (código $?)"
echo "$(date +%T) CADEIA CONCLUÍDA"

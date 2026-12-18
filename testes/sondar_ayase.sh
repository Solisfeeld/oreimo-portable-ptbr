#!/usr/bin/env bash
# Boots repetidos até o título, em ambiente isolado: limpo (sem save nem cache) e com estado, PT e JP.
set -u
cd "$(dirname "$0")/.."
R=ferramentas/ppsspp/rodar_ppsspp.sh; K=ferramentas/ppsspp/cenarios/sondar_titulo.py
PT=$(realpath entrega/Oreimo_Disco1_PTBR.iso); JP=$(realpath "Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso")
SD=build/ppsspp/config/ppsspp/PSP/SAVEDATA; BK=build/checkpoints/SAVEDATA_backup_antes_dicas/NPJH50568; O=testes/visuais/v71_ayase
L=testes/relatorios/encerramento_disco1/ayase.log; : > $L
limpar() { rm -rf "$SD/NPJH50568" build/ppsspp/cache/* build/ppsspp/config/ppsspp/PSP/SYSTEM/CACHE/*; }
estado() { rm -rf "$SD/NPJH50568"; cp -a "$BK" "$SD/"; }
for i in 1 2 3 4 5 6 7 8; do
  limpar; $R "$PT" $K $O/PT_limpo_$i --rotulo PT_limpo >> $L 2>&1; echo "PT_limpo_$i exit=$?" >> $L
  estado; $R "$PT" $K $O/PT_estado_$i --rotulo PT_estado >> $L 2>&1; echo "PT_estado_$i exit=$?" >> $L
done
for i in 1 2 3 4; do
  limpar; $R "$JP" $K $O/JP_limpo_$i --rotulo JP_limpo >> $L 2>&1; echo "JP_limpo_$i exit=$?" >> $L
  estado; $R "$JP" $K $O/JP_estado_$i --rotulo JP_estado >> $L 2>&1; echo "JP_estado_$i exit=$?" >> $L
done
estado; echo FIM >> $L

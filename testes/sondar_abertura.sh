#!/usr/bin/env bash
# Primeira execução: sem save nem cache, respondendo à pergunta de criar dados salvos. PT e JP.
set -u
cd "$(dirname "$0")/.."
R=ferramentas/ppsspp/rodar_ppsspp.sh; K=ferramentas/ppsspp/cenarios/sondar_abertura.py
PT=$(realpath "${ISO:-entrega/Oreimo_Disco1_PTBR.iso}"); JP=$(realpath "Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso")
SD=build/ppsspp/config/ppsspp/PSP/SAVEDATA; BK=build/checkpoints/SAVEDATA_backup_antes_dicas/NPJH50568; O=testes/visuais/v72_abertura
L=testes/relatorios/encerramento_disco1/abertura.log; : >> $L
limpar() { rm -rf "$SD/NPJH50568" build/ppsspp/cache/* build/ppsspp/config/ppsspp/PSP/SYSTEM/CACHE/*; }
estado() { rm -rf "$SD/NPJH50568"; cp -a "$BK" "$SD/"; }
limpar; $R "$PT" $K $O/PT_limpo_resp --circulo 40 >> $L 2>&1; echo "PT_limpo_resp exit=$?" >> $L
limpar; $R "$JP" $K $O/JP_limpo_resp --circulo 40 >> $L 2>&1; echo "JP_limpo_resp exit=$?" >> $L
estado; echo FIM >> $L

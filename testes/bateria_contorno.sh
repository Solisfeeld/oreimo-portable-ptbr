#!/usr/bin/env bash
# Rodada do contorno de Autossalvar/Pular/Auto: memória JP × PT na Conversa a Dois, sg_systex inteiro no jogo (ISO de teste) e regressão no PPSSPP.
set -u
cd "$(dirname "$0")/.."
RUN=ferramentas/ppsspp/rodar_ppsspp.sh; K=ferramentas/ppsspp/cenarios; CP=AKYO_0010A_fim_t15
C=$(realpath build/iso_teste/candidata_avisos.iso); J=$(realpath "Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso"); I=$(realpath build/iso_teste/insp_avisos.iso)
$RUN "$J" $K/sondar_selos_ram.py testes/visuais/v76_selos_ram_JP --iso "$J" --checkpoint $CP --arquivo build/avisos_estudo/ram_conversa_jp.bin --bloco 16 --prazo 230; echo "ram JP exit=$?"
$RUN "$I" $K/teste_avisos.py testes/visuais/v78_avisos_inteiros --iso "$I" --checkpoint $CP --duracao 45; echo "avisos inteiros exit=$?"
rm -f "$I"
$RUN "$C" $K/teste_cena.py testes/visuais/v78_inicio --iso "$C" --cenas AKYO_0000A AKYO_0010A --novo-jogo; echo "inicio exit=$?"
$RUN "$C" $K/teste_interface.py testes/visuais/v78_interface --iso "$C" --checkpoint $CP; echo "interface exit=$?"
$RUN "$C" $K/teste_extras.py testes/visuais/v78_extras --iso "$C"; echo "extras exit=$?"
rm -rf build/ppsspp/config/ppsspp/PSP/SAVEDATA/NPJH50568; cp -a build/checkpoints/SAVEDATA_backup_antes_dicas/NPJH50568 build/ppsspp/config/ppsspp/PSP/SAVEDATA/
echo FIM_CONTORNO

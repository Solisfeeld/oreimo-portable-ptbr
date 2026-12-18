#!/usr/bin/env bash
# Rodada dos Extras e avisos: capturas reais da ISO candidata, do JP e experimento do formato P8.
set -u
cd "$(dirname "$0")/.."
C=$(realpath build/iso_teste/candidata.iso); J=$(realpath "Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso")
R=ferramentas/ppsspp/rodar_ppsspp.sh; K=ferramentas/ppsspp/cenarios; L=testes/relatorios/encerramento_disco1/12_rodada_extras.log; CP=AKYO_0010A_fim_t15
: > $L
rm -rf testes/visuais/v67_extras testes/visuais/v67_avisos_PT testes/visuais/v67_avisos_JP testes/visuais/v67_p8_PT_P8
$R "$C" $K/explorar_extras.py testes/visuais/v67_extras --itens 5 > /dev/null 2>&1; echo "extras PT exit=$?" >> $L
python3 ferramentas/iso_troca_textura.py "$C" build/iso_teste/insp_p8.iso bl_voiceon.gim build/experimentos_p8/sg_hint_good_PT_P8.gim >> $L 2>&1
I=$(realpath build/iso_teste/insp_p8.iso); $R "$I" $K/teste_interface.py testes/visuais/v67_p8_PT_P8 --iso "$I" --checkpoint $CP > /dev/null 2>&1; echo "p8 PT exit=$?" >> $L; rm -f "$I"
$R "$C" $K/teste_avisos.py testes/visuais/v67_avisos_PT --iso "$C" --checkpoint $CP > /dev/null 2>&1; echo "avisos PT exit=$?" >> $L
$R "$J" $K/teste_avisos.py testes/visuais/v67_avisos_JP --iso "$J" --checkpoint $CP > /dev/null 2>&1; echo "avisos JP exit=$?" >> $L
echo FIM >> $L

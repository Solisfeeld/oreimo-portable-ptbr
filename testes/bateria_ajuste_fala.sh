#!/usr/bin/env bash
# ISO com a quebra de @173: a cena, o Histórico, a velocidade do texto e a boca em vídeo (JP original como referência).
set -u
cd "$(dirname "$0")/.."
PRE=${1:-v88}; ISO=$(realpath build/iso_teste/Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso); APR=$(realpath entrega/Oreimo_Disco1_PTBR.iso)
RUN=ferramentas/ppsspp/rodar_ppsspp.sh; K=ferramentas/ppsspp/cenarios; CP=AKYO_0010A_fim_t15; I=build/iso_teste/insp_boca.iso
AUD=build/ppsspp/config/ppsspp/PSP/AUDIO; VID=build/ppsspp/config/ppsspp/PSP/VIDEO
$RUN "$ISO" $K/teste_cena.py testes/visuais/${PRE}_inicio --iso "$ISO" --cenas AKYO_0000A AKYO_0010A --novo-jogo; echo "inicio exit=$?"
$RUN "$ISO" $K/teste_rodapes.py testes/visuais/${PRE}_rodapes --iso "$ISO" --checkpoint $CP; echo "rodapes exit=$?"
$RUN "$ISO" $K/sondar_boca.py testes/visuais/${PRE}_ritmo_base_jp --iso "$ISO" --quadros 14 --intervalo 0.12 --max 70; echo "ritmo base_jp exit=$?"
$RUN "$APR" $K/sondar_boca.py testes/visuais/${PRE}_ritmo_aprovada --iso "$APR" --quadros 14 --intervalo 0.12 --max 70; echo "ritmo aprovada exit=$?"
for V in jp base_jp aprovada; do
  case $V in
    jp) python3 ferramentas/iso_gravacao_jp.py BKIR_0125A "$I" --saltar-bloco 566 | tail -1 | cut -c1-70;;
    base_jp) python3 ferramentas/iso_gravacao_jp.py BKIR_0125A "$I" --base build/saida_base_jp --base-jp --saltar-bloco 566 | tail -1 | cut -c1-70;;
    aprovada) python3 ferramentas/iso_gravacao_jp.py BKIR_0125A "$I" --base build/saida --saltar-bloco 566 | tail -1 | cut -c1-70;;
  esac
  R=$(realpath "$I"); D=testes/gravacao/${PRE}_boca_$V; mkdir -p "$D"
  OREIMO_GRAVAR=1 $RUN "$R" $K/sondar_boca.py "$D" --iso "$R" --espera 7.5 --ate 606 --max 200; echo "boca $V exit=$?"
  W=$(ls -t $AUD/*.wav 2>/dev/null | head -1); [ -n "$W" ] && mv "$W" "$D/gravacao.wav"
  A=$(ls -t $VID/*.avi 2>/dev/null | head -1); [ -n "$A" ] && mv "$A" "$D/gravacao.avi"
  rm -f "$R"
done
rm -rf build/ppsspp/config/ppsspp/PSP/SAVEDATA/NPJH50568; cp -a build/checkpoints/SAVEDATA_backup_antes_dicas/NPJH50568 build/ppsspp/config/ppsspp/PSP/SAVEDATA/
echo FIM_AJUSTE

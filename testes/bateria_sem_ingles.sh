#!/usr/bin/env bash
# ISO de teste sem arquivos do patch inglês: regressão no PPSSPP, amostra de rotas, vozes e o trecho de BKIR_0125A nas duas ISOs.
set -u
cd "$(dirname "$0")/.."
PRE=${1:-v81}; ISO=$(realpath build/iso_teste/teste_sem_en.iso); RUN=ferramentas/ppsspp/rodar_ppsspp.sh; K=ferramentas/ppsspp/cenarios; CP=AKYO_0010A_fim_t15
AUD=build/ppsspp/config/ppsspp/PSP/AUDIO; VID=build/ppsspp/config/ppsspp/PSP/VIDEO
$RUN "$ISO" $K/teste_interface.py testes/visuais/${PRE}_interface --iso "$ISO" --checkpoint $CP; echo "interface exit=$?"
$RUN "$ISO" $K/teste_rodapes.py testes/visuais/${PRE}_rodapes --iso "$ISO" --checkpoint $CP; echo "rodapes exit=$?"
$RUN "$ISO" $K/teste_extras.py testes/visuais/${PRE}_extras --iso "$ISO"; echo "extras exit=$?"
$RUN "$ISO" $K/capturar_titulo.py testes/visuais/${PRE}_titulo --seq right,right,down,left,left; echo "titulo exit=$?"
for CENA in BKIR_0000A CKUR_0000A DSAO_0009G EMAN_0000A FAYA_0001A GIFG_0000A JROC_0000E; do
  I=build/iso_teste/insp_sem_en.iso
  python3 ferramentas/iso_gravacao_jp.py $CENA "$I" --base build/saida_sem_en --base-jp > /dev/null || { echo "$CENA ISO falhou"; continue; }
  I=$(realpath "$I")
  $RUN "$I" $K/teste_cena.py testes/visuais/${PRE}_$CENA --iso "$I" --cenas AKYO_0000A --novo-jogo; echo "$CENA exit=$?"
  rm -f "$I"
done
OREIMO_GRAVAR=1 $RUN "$ISO" $K/gravar_vozes.py testes/gravacao/${PRE}_vozes_AKYO_0000A --iso "$ISO" --ate-bloco 179; echo "vozes exit=$?"
W=$(ls -t $AUD/*.wav 2>/dev/null | head -1); [ -n "$W" ] && mv "$W" testes/gravacao/${PRE}_vozes_AKYO_0000A/gravacao.wav
A=$(ls -t $VID/*.avi 2>/dev/null | head -1); [ -n "$A" ] && rm -f "$A"
LENTOS=$(seq 579 620 | tr '\n' ' ')
for V in aprovada teste; do
  I=build/iso_teste/insp_voz.iso
  if [ $V = teste ]; then python3 ferramentas/iso_gravacao_jp.py BKIR_0125A "$I" --base build/saida_sem_en --base-jp > /dev/null
  else python3 ferramentas/iso_gravacao_jp.py BKIR_0125A "$I" --base build/saida > /dev/null; fi
  I=$(realpath "$I")
  OREIMO_GRAVAR=1 $RUN "$I" $K/gravar_vozes.py testes/gravacao/${PRE}_BKIR_0125A_$V --iso "$I" --ate-bloco 620 --espera 1.0 --lento-em $LENTOS --lento 6 --max 1200; echo "BKIR_0125A $V exit=$?"
  W=$(ls -t $AUD/*.wav 2>/dev/null | head -1); [ -n "$W" ] && mv "$W" testes/gravacao/${PRE}_BKIR_0125A_$V/gravacao.wav
  A=$(ls -t $VID/*.avi 2>/dev/null | head -1); [ -n "$A" ] && rm -f "$A"
  rm -f "$I"
done
rm -rf build/ppsspp/config/ppsspp/PSP/SAVEDATA/NPJH50568; cp -a build/checkpoints/SAVEDATA_backup_antes_dicas/NPJH50568 build/ppsspp/config/ppsspp/PSP/SAVEDATA/
echo FIM_SEM_INGLES

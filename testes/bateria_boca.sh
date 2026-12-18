#!/usr/bin/env bash
# Boca nas falas restauradas de BKIR_0125A: mesma sequência na ISO aprovada e na de base japonesa, com a Kirino na tela.
set -u
cd "$(dirname "$0")/.."
PRE=${1:-v87}; RUN=ferramentas/ppsspp/rodar_ppsspp.sh; K=ferramentas/ppsspp/cenarios; I=build/iso_teste/insp_boca.iso
for V in aprovada base_jp; do
  if [ $V = base_jp ]; then
    python3 ferramentas/iso_gravacao_jp.py BKIR_0125A "$I" --base build/saida_base_jp --base-jp --saltar-bloco 566 | tail -1 | cut -c1-70
  else
    python3 ferramentas/iso_gravacao_jp.py BKIR_0125A "$I" --base build/saida --saltar-bloco 566 | tail -1 | cut -c1-70
  fi
  R=$(realpath "$I")
  $RUN "$R" $K/sondar_boca.py testes/visuais/${PRE}_boca_$V --iso "$R" --quadros 14 --intervalo 0.12 --max 520; echo "$V exit=$?"
  rm -f "$R"
done
echo FIM_BOCA

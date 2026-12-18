#!/usr/bin/env bash
# Fase 14 (2ª parte): Álbum (roteiro próprio: a 1ª opção dos Extras do Disco 2 é o quebra-blocos) e rajada de quadros no início
# das cenas com cartão CG30x (o percorrer não captura o cartão: o oráculo salta do bloco inicial para a 1ª fala).
set -uo pipefail
cd /home/mike/Documentos/Oreimo
B=testes/inspecao_f14; X=$B/iso_e_testes.sh; RJ=$B/roteiros/rajada_f14.py
ISO=build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso
c() { echo "##### $1 $(date +%T)"; }
c album; $B/executar.sh f14_album "$ISO" $B/roteiros/extras_album_f14.py
c _BKIR_0017A; $X _BKIR_0017A f14 "RAJ303|$RJ|--segundos 14"
c _DSAO_0020A; $X _DSAO_0020A f14 "RAJ307|$RJ|--segundos 14"
c _KIFK_0001T; $X _KIFK_0001T f14 "RAJ310|$RJ|--segundos 14"
echo "##### fim $(date +%T)"

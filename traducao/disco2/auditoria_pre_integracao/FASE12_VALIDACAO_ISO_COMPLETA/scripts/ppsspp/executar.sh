#!/usr/bin/env bash
# Fase 12: executa um roteiro no perfil DESCARTÁVEL build/ppsspp_f12 e confere os cartões depois.
# Antes de cada execução o SAVEDATA descartável volta ao estado inicial (build/ppsspp_f12/inicial), para nenhum Record
# obtido numa execução vazar para a seguinte. O SAVEDATA do projeto (build/ppsspp) não é usado; só é conferido por hash.
# uso: executar.sh NOME ISO ROTEIRO [args...]   (saída: testes/inspecao_f12/execucoes/NOME)
set -uo pipefail
ROOT=/home/mike/Documentos/Oreimo; cd "$ROOT"; B=testes/inspecao_f12
NOME=$1; ISO=$(realpath "$2"); ROT=$3; shift 3
OUT=$B/execucoes/$NOME; mkdir -p "$OUT"
SD=build/ppsspp_f12/config/ppsspp/PSP/SAVEDATA
rm -rf "$SD"; mkdir -p "$SD"; cp -r build/ppsspp_f12/inicial/SAVEDATA/. "$SD"/
(cd "$SD" && find . -type f | sort | xargs sha256sum) | diff -q - $B/savedata_f12_inicial.sha >/dev/null || { echo "!!! SAVEDATA descartável não voltou ao inicial"; exit 1; }
sha256sum "$ISO" | cut -c1-64 > "$OUT/iso.sha256"; echo "$ISO" > "$OUT/iso.txt"
echo "início $(date +%F_%T); SAVEDATA descartável restaurado ao inicial" > "$OUT/cartoes.txt"
$B/rodar_ppsspp_f12.sh "$ISO" "$ROT" "$OUT" --iso "$ISO" "$@" > "$OUT/execucao.log" 2>&1; RC=$?
echo "rc=$RC fim $(date +%F_%T)" >> "$OUT/cartoes.txt"
P=$( (cd build/ppsspp/config/ppsspp/PSP/SAVEDATA && find . -type f | sort | xargs sha256sum) | diff -q - $B/savedata_projeto_antes.sha >/dev/null && echo INALTERADO || echo "ALTERADO!!!")
echo "SAVEDATA do projeto (build/ppsspp): $P" >> "$OUT/cartoes.txt"
(cd "$SD" && find . -type f | sort | xargs sha256sum) > "$OUT/savedata_f12_depois.sha"
echo "SAVEDATA descartável: $(diff <(cut -c1-64 $B/savedata_f12_inicial.sha) <(cut -c1-64 $OUT/savedata_f12_depois.sha) >/dev/null && echo 'igual ao inicial' || echo 'gravado pelo jogo (descartável; registrado)')" >> "$OUT/cartoes.txt"
cat "$OUT/cartoes.txt"; tail -2 "$OUT/execucao.log"

#!/usr/bin/env bash
# Fase 13: gera UMA ISO temporária de inspeção (pasta inteira de CENA no lugar do prólogo, a partir da ISO de ensaio da Fase 11
# ou da ISO JP original), confere que o OBJ é o da ISO de base, roda os testes pedidos (um por vez) e apaga a ISO.
#   uso: iso_e_testes.sh CENA f11|jp "NOME|roteiro|args" ...
set -uo pipefail
ROOT=/home/mike/Documentos/Oreimo; cd "$ROOT"; B=testes/inspecao_f13
CENA=$1; DE=$2; shift 2
case $DE in
  f13) BASE="build/fase13/raiz/build/iso_teste/F13_candidata_editorial.iso" ;;
  jp)  BASE="Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso" ;;
  *) echo "base inválida"; exit 1 ;;
esac
ISO=build/iso_teste/Oreimo_D2_f13_insp_${DE}_${CENA}.iso
REG=$B/registro_isos.tsv; [ -f $REG ] || printf "cena\tbase\tiso\tbytes\tsha256\tcriada\tconferencia\ttestes\tapagada\n" > $REG
[ -e "$ISO" ] && { echo "!!! $ISO já existe"; exit 1; }
LOG=$B/execucoes/build_${DE}_$CENA; mkdir -p $LOG
python3 $B/ferramentas/iso_inspecao_pasta_d2_f13.py "$CENA" "$ISO" --de $DE > $LOG/build.log 2>&1 || { echo "!!! build falhou"; cat $LOG/build.log; rm -f "$ISO"; exit 1; }
SHA=$(sha256sum "$ISO" | cut -c1-64); TAM=$(stat -c %s "$ISO"); CRI=$(date +%F_%T)
python3 - "$ISO" "$CENA" "$BASE" > $LOG/conferencia.txt 2>&1 <<'PY'
import sys; sys.path.insert(0,"/home/mike/Documentos/Oreimo/ferramentas")
import isofs, oreimo_script as osc
iso, cena, base = sys.argv[1:4]
R = "/PSP_GAME/INSDIR/RES.DAT"
a = osc.ResDat(isofs.read_file(base, R)).obj(cena)
b = osc.ResDat(isofs.read_file(iso, R)).obj("_AKYO_0000A")
print(f"OBJ de {cena} na ISO de base ({base}) x _AKYO_0000A na ISO de inspeção: {len(a)} x {len(b)} bytes")
print("CONFERENCIA:", "IDENTICO_A_BASE" if a == b else "DIFERENTE")
PY
cat $LOG/conferencia.txt; CF=$(grep -o "CONFERENCIA: .*" $LOG/conferencia.txt | cut -d' ' -f2)
FEITOS=""
if [ "$CF" = IDENTICO_A_BASE ]; then
  for T in "$@"; do
    IFS='|' read -r NOME RT TA <<< "$T"
    echo "=== $NOME $(date +%T)"
    $B/executar.sh "${DE}_${CENA}_$NOME" "$ISO" "$RT" $TA
    FEITOS="$FEITOS $NOME"
  done
fi
rm -f "$ISO"; AP=$([ -e "$ISO" ] && echo NAO || echo SIM)
printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" "$CENA" "$DE" "$ISO" "$TAM" "$SHA" "$CRI" "$CF" "$FEITOS" "$AP" >> $REG
echo "ISO apagada: $AP"; df -h /home | tail -1

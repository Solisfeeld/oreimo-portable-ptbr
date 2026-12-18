#!/usr/bin/env bash
# Recria as ISOs derivadas a partir das ISOs originais (já conferidas) e dos patches xdelta3 (ARQUIVAMENTO/patches_iso/, pacote P00).
# Uso (na raiz do projeto): bash ARQUIVAMENTO/restaurar_isos.sh [filtro]   — filtro opcional: parte do caminho da ISO (ex.: entrega)
set -euo pipefail
cd "$(dirname "$0")/.."
declare -A ORIG=([JP1]="Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso" [EN1]="Ore no Imouto (English v1) Disc 1/Ore no Imouto (English v1) Disc 1.iso" \
                 [JP2]="Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso" [EN2]="Ore no Imouto (English v1) Disc 2/Ore no Imouto (English v1) Disc 2.iso")
ok=0; ruim=0
while IFS=$'\t' read -r iso bytes md5 sha origem patch bpatch shapatch conf; do
  [[ "$iso" == iso_derivada ]] && continue
  [[ -n "${1:-}" && "$iso" != *"$1"* ]] && continue
  src="${ORIG[$origem]}"; [[ -f "$src" ]] || { echo "FALTA a ISO original $src"; ruim=$((ruim+1)); continue; }
  mkdir -p "$(dirname "$iso")"
  xdelta3 -d -f -s "$src" "ARQUIVAMENTO/patches_iso/$patch" "$iso"
  if [[ "$(sha256sum "$iso" | cut -d' ' -f1)" == "$sha" ]]; then echo "OK  $iso"; ok=$((ok+1)); else echo "SHA DIFERENTE  $iso"; ruim=$((ruim+1)); fi
done < ARQUIVAMENTO/PATCHES_ISO.tsv
echo "ISOs recriadas: $ok OK, $ruim com problema"

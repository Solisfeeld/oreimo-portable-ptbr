#!/usr/bin/env bash
# Rodada de ajustes finais: reconstrói, bateria estática e no PPSSPP, e a prova dos selos BOA!!/RUIM! num espaço que mostra a textura inteira.
set -u
cd "$(dirname "$0")/.."
R=testes/relatorios/encerramento_disco1/rodada_ajustes
python3 ferramentas/construir.py --saida build/iso_teste/candidata.iso 2>&1 | tail -1 | cut -c1-100
ISO=build/iso_teste/candidata.iso REF=entrega/Oreimo_Disco1_PTBR.iso testes/bateria_encerramento.sh $R
md5sum build/iso_teste/candidata.iso; sha256sum build/iso_teste/candidata.iso
python3 - <<'P'
import sys
sys.path.insert(0,'ferramentas'); sys.path.insert(0,'testes')
import isofs, verificar_recursos_finais as v
from pathlib import Path
pt=v.folhas(isofs.read_file('build/iso_teste/candidata.iso',v.RES))
for n in ('good','bad'):
    Path(f'build/experimentos_p8/sg_hint_{n}_PT_final.gim').write_bytes(v.gims(n,pt[f'/image_main/sg_hint_{n}.gim'])[0][1])
P
C=$(realpath build/iso_teste/candidata.iso); RUN=ferramentas/ppsspp/rodar_ppsspp.sh; K=ferramentas/ppsspp/cenarios; CP=AKYO_0010A_fim_t15
$RUN "$C" $K/teste_cena.py testes/visuais/v74_inicio --iso "$C" --cenas AKYO_0000A AKYO_0010A --novo-jogo; echo "inicio exit=$?"
$RUN "$C" $K/teste_interface.py testes/visuais/v74_interface --iso "$C" --checkpoint $CP; echo "interface exit=$?"
$RUN "$C" $K/teste_extras.py testes/visuais/v74_extras --iso "$C"; echo "extras exit=$?"
$RUN "$C" $K/teste_avisos.py testes/visuais/v74_avisos --iso "$C" --checkpoint $CP; echo "avisos exit=$?"
for n in bad good; do
  python3 ferramentas/iso_troca_textura.py "$C" build/iso_teste/insp_selo.iso al_new.gim.gz build/experimentos_p8/sg_hint_${n}_PT_final.gim | cut -c1-90
  I=$(realpath build/iso_teste/insp_selo.iso); $RUN "$I" $K/teste_extras.py testes/visuais/v74_selo_$n --iso "$I"; echo "selo $n exit=$?"; rm -f "$I"
done
J=$(realpath "Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso")
python3 ferramentas/iso_troca_textura.py "$C" build/iso_teste/insp_selo.iso al_new.gim.gz build/experimentos_p8/sg_hint_bad_JP_P4.gim | cut -c1-90
I=$(realpath build/iso_teste/insp_selo.iso); $RUN "$I" $K/teste_extras.py testes/visuais/v74_selo_JPbad --iso "$I"; echo "selo JP exit=$?"; rm -f "$I"
rm -rf build/ppsspp/config/ppsspp/PSP/SAVEDATA/NPJH50568; cp -a build/checkpoints/SAVEDATA_backup_antes_dicas/NPJH50568 build/ppsspp/config/ppsspp/PSP/SAVEDATA/
echo FIM_AJUSTES

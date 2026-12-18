#!/bin/bash
# Uso: carregar_slot.sh PASTA_SESSAO SLOT(1-6)  — título -> Continuar -> save No. SLOT -> Sim (servidor_comandos já PRONTO)
cd /home/mike/Documentos/Oreimo
S=$1; N=$2
for i in $(seq 1 90); do [ -f $S/PRONTO ] && break; timeout 2 tail -f /dev/null; done
C=("wait 14" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 3"
   "press right 4" "wait 1" "press circle 4" "wait 3")
for k in $(seq 2 $N); do C+=("press down 4" "wait 0.6"); done
C+=("shot carregar_slot$N" "press circle 4" "wait 2" "press left 4" "wait 0.6" "press circle 4" "wait 8" "shot carregado_slot$N" "read 0x08B0B1E8 4")
python3 ferramentas/ppsspp/cmd.py $S "${C[@]}" --prazo 200 | tail -1

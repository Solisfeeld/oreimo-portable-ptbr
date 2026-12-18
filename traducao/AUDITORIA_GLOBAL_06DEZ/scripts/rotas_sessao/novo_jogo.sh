#!/bin/bash
# Uso: novo_jogo.sh PASTA_SESSAO — título -> Novo jogo (o cursor já está em "Novo jogo"; servidor_comandos já PRONTO)
cd /home/mike/Documentos/Oreimo
S=$1
for i in $(seq 1 90); do [ -f $S/PRONTO ] && break; timeout 2 tail -f /dev/null; done
C=("wait 14" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 3"
   "shot menu_novo_jogo" "press circle 4" "wait 6" "shot novo_jogo_iniciado")
python3 ferramentas/ppsspp/cmd.py $S "${C[@]}" --prazo 200 | tail -1

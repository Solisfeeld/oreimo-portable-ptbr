#!/bin/bash
# uso: sessao.sh ISO SAIDA ROTA
cd /home/mike/Documentos/Oreimo
OREIMO_GRAVAR=1 ferramentas/ppsspp/rodar_ppsspp.sh "$(realpath "$1")" ferramentas/ppsspp/cenarios/servidor_comandos.py "$2" > /dev/null 2>&1 &
for i in $(seq 1 90); do [ -f "$2/PRONTO" ] && break; sleep 2; done
mapfile -t C < "$3"
python3 ferramentas/ppsspp/cmd.py "$2" "${C[@]}" --prazo 300 > "$2/resultado_cmd.txt" 2>&1
wait
ls -t build/ppsspp/config/ppsspp/PSP/VIDEO/ | head -1 > "$2/VIDEO.txt"

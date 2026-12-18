#!/bin/bash
# uso: d1rec.sh ISO SAIDA TEXTO_ANTES_DA_JANELA [gravar]
cd /home/mike/Documentos/Oreimo
ISO="$1"; S="$2"; T="$3"; BASE=""; mkdir -p "$S"
if [ "$4" = "gravar" ]; then export OREIMO_GRAVAR=1; fi
ferramentas/ppsspp/rodar_ppsspp.sh "$(realpath "$ISO")" ferramentas/ppsspp/cenarios/servidor_comandos.py "$S" > "$S/rodar.log" 2>&1 &
for i in $(seq 1 90); do [ -f "$S/PRONTO" ] && break; sleep 2; done
python3 ferramentas/ppsspp/cmd.py "$S" "wait 14" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 3" "press circle 4" "wait 8" > "$S/inicio.out"
for k in $(seq -w 1 200); do
  r=$(python3 ferramentas/ppsspp/cmd.py "$S" "press circle 4" "wait 2.2" "shot s$k" "find $T" | tail -1)
  n=$(echo "$r" | sed 's/.*-> //'); echo "$k $n" >> "$S/achou.txt"
  [ -z "$BASE" ] && BASE=$n
  if [ "$n" -gt "$BASE" ] 2>/dev/null; then echo "PAROU s$k (base $BASE)" >> "$S/achou.txt"; break; fi
done
python3 ferramentas/ppsspp/cmd.py "$S" "wait 1" "shot w0" "press circle 4" "wait 2.2" "shot w1" "wait 1.5" "press left 4" "wait 2" "shot wL1" "wait 1.5" "press left 4" "wait 2" "shot wL2" "press square 4" "wait 1.5" "shot wQ" "press circle 4" "wait 2.2" "shot wR1" "press circle 4" "wait 2.2" "shot wR2" "press circle 4" "wait 2.2" "shot wR3" > "$S/janela.out"
python3 ferramentas/ppsspp/cmd.py "$S" quit > /dev/null
wait
[ "$4" = "gravar" ] && ls -t build/ppsspp/config/ppsspp/PSP/VIDEO/ | head -1 > "$S/VIDEO.txt"
echo FIM >> "$S/achou.txt"

#!/bin/bash
cd /home/mike/Documentos/Oreimo
S=testes/visuais/etapaE_07dez/s70_d2INSP_PASTA_GSEN0000A_EXP_ate_GSEN0003A_record47_sw1x
ferramentas/ppsspp/rodar_ppsspp.sh build/iso_teste/Oreimo_D2_insp_pasta_GSEN0000A_EXP_07dez.iso ferramentas/ppsspp/cenarios/servidor_comandos.py $S > $S/rodar.log 2>&1 &
for i in $(seq 1 90); do [ -f $S/PRONTO ] && break; sleep 2; done
python3 ferramentas/ppsspp/cmd.py $S "wait 14" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 3" "press circle 4" "wait 8" > /dev/null
for k in $(seq -w 1 400); do
  r=$(python3 ferramentas/ppsspp/cmd.py $S "press circle 4" "wait 2.2" "shot s$k" "find amordaçá-lo" | tail -1)
  echo "$k $r" | sed 's/OK find amordaçá-lo -> //' >> $S/achou.txt
  n=$(echo "$r" | sed 's/.*-> //')
  if [ "$n" -ge 2 ] 2>/dev/null; then echo "PAROU em s$k (copias=$n)" >> $S/achou.txt; break; fi
done
echo FIM_LACO >> $S/achou.txt

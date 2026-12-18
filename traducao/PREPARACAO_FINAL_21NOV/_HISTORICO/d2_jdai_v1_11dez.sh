#!/bin/bash
# Uso: d2_jdai.sh SESSAO [PRIMEIRA(0-6)]      (11/12/2026)
# Com uma sessão do servidor_comandos (D2) parada no menu Extras → "Cenários extras" e o cursor na heroína PRIMEIRA (padrão 0 = Kirino),
# percorre as heroínas da esquerda para a direita: ○ → confere a cena (0x08B0B1E4) → piloto sem modo pular, 1 captura por caixa
# (planos AG/ROTAS_08DEZ/planos_piloto/d2_jdai_JDAI_000?A.json) → o jogo volta ao menu → → para a próxima.
# Heroína bloqueada (a cena não muda depois do ○) é registrada e pulada. Jogo normal: só botões e leitura de RAM.
cd /home/mike/Documentos/Oreimo || exit 1
S=$1; I0=${2:-0}
P=traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/planos_piloto
CENAS=(_JDAI_0000A _JDAI_0001A _JDAI_0002A _JDAI_0003A _JDAI_0004A _JDAI_0007A _JDAI_0006A)   # ordem do menu: Kirino Kuroneko Saori Manami Ayase Kanako Sena
IDX=(217 218 219 220 221 223 222)
for i in $(seq "$I0" 6); do
  c=${CENAS[$i]}
  [ "$i" -gt "$I0" ] && python3 ferramentas/ppsspp/cmd.py "$S" "press right 4" "wait 1" --prazo 20 > /dev/null
  r=$(python3 ferramentas/ppsspp/cmd.py "$S" "shot menu_$c" "press circle 6" "wait 5" "read 0x08B0B1E4 4" --prazo 40 | grep -o '"[0-9a-f]\{8\}"' | tr -d '"')
  n=$((16#${r:0:2}))
  if [ "$n" != "${IDX[$i]}" ]; then echo "$(date +%T) $c: cena após ○ = $n (esperado ${IDX[$i]}) → bloqueada ou fora do menu; pulando"; continue; fi
  cp "$P/d2_jdai_${c#_}.json" "$S/"
  python3 ferramentas/ppsspp/cmd.py "$S" "piloto $S/d2_jdai_${c#_}.json" --prazo 1300 > "$S/piloto_${c#_}_falas.out" 2>&1
  echo "$(date +%T) $c: $(tail -1 "$S/piloto_${c#_}_falas.out" | cut -c1-160) | capturas f_: $(ls "$S"/capturas/f_${c}_*_a.png 2>/dev/null | wc -l)"
  python3 ferramentas/ppsspp/cmd.py "$S" "wait 4" "shot volta_$c" --prazo 20 > /dev/null
done
echo "$(date +%T) fim"

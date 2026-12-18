#!/bin/bash
# v4 12/12: "local i" em encerrar/abrir (o laço de espera sobrescrevia a heroína: depois de um travamento a repetição abria a seguinte; s115)
# Uso: [SUF=_falas] d2_jdai.sh ISO PREFIXO_SESSAO [PRIMEIRA(0-6)] [ULTIMA(0-6)]   (11/12/2026; v3 12/12: SUF escolhe o plano
#   d2_jdai_JDAI_000?A${SUF}.json — "_falas" = passe dirigido fala a fala; v2 em PF/_HISTORICO/d2_jdai_v2_12dez.sh; v1 idem _v1_11dez)
# Cenários extras (_JDAI) do D2 em jogo normal, com o cartão como está (Conexão de dados já feita). Abre a própria sessão do
# servidor_comandos (testes/visuais/etapaE_09dez/<PREFIXO>r<k>), vai de título → Extras → "Cenários extras" → heroína i
# (ordem do menu: 0 Kirino, 1 Kuroneko, 2 Saori, 3 Manami, 4 Ayase, 5 Kanako, 6 Sena) e roda o piloto com o plano
# AG/ROTAS_08DEZ/planos_piloto/d2_jdai_JDAI_000?A.json (modo "observar": o modo auto do jogo avança; 1 captura por caixa).
# Travamento do PPSSPP (piloto com erro): encerra o emulador isolado, abre sessão nova e repete a MESMA heroína (até 3 vezes).
# Heroína bloqueada (a cena não muda depois do ○) é registrada e pulada. Só botões e leitura de RAM. Parar: arquivo PARAR_LOTE
# em testes/visuais/etapaE_09dez.
cd /home/mike/Documentos/Oreimo || exit 1
ISO=$1; PRE=$2; I0=${3:-0}; I1=${4:-6}
BASE=testes/visuais/etapaE_09dez; P=traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/planos_piloto
CENAS=(_JDAI_0000A _JDAI_0001A _JDAI_0002A _JDAI_0003A _JDAI_0004A _JDAI_0007A _JDAI_0006A)
IDX=(217 218 219 220 221 223 222)
k=0; S=""; PID=""
encerrar() {
  [ -n "$S" ] && timeout 25 python3 ferramentas/ppsspp/cmd.py "$S" "quit" --prazo 20 > /dev/null 2>&1
  local i; for i in $(seq 1 10); do pgrep -x PPSSPPSDL > /dev/null || break; sleep 2; done
  pgrep -x PPSSPPSDL > /dev/null && { echo "$(date +%T) emulador isolado não saiu; kill -9"; kill -9 $(pgrep -x PPSSPPSDL); sleep 3; }
  for p in $(pgrep -f "servidor_comandos.py --porta"); do kill "$p" 2>/dev/null; done
  [ -n "$PID" ] && wait "$PID" 2>/dev/null; S=""; PID=""
}
abrir() {   # sessão nova até o menu "Cenários extras" com o cursor na heroína $1
  k=$((k + 1)); S=$BASE/${PRE}r${k}; mkdir -p "$S"
  ferramentas/ppsspp/rodar_ppsspp.sh "$ISO" ferramentas/ppsspp/cenarios/servidor_comandos.py "$S" > "$S/rodar.log" 2>&1 &
  PID=$!
  local i; for i in $(seq 1 90); do [ -f "$S/PRONTO" ] && break; sleep 2; done
  [ -f "$S/PRONTO" ] || { echo "$(date +%T) sessão $S não ficou pronta"; return 1; }
  local C=("wait 14" "press start 6" "wait 4" "press start 6" "wait 3" "press start 6" "wait 4" "press start 6" "wait 3" "shot titulo"
           "press start 6" "wait 4" "shot titulo_menu" "press down 4" "wait 1" "press left 4" "wait 1" "shot titulo_extras" "press circle 6" "wait 4")
  for j in 1 2 3 4 5 6; do C+=("press right 4" "wait 0.7"); done
  C+=("shot extras" "read 0x08B0B1E4 4")
  local r; r=$(python3 ferramentas/ppsspp/cmd.py "$S" "${C[@]}" --prazo 150 | grep -o '"[0-9a-f]\{8\}"' | tail -1 | tr -d '"')
  # trava de segurança: nos menus a cena é 0 (_AASTARTPOINT); outra cena = navegação errada (ex. Novo jogo iniciado) → aborta
  [ "$r" = "00000000" ] || { echo "$(date +%T) navegação errada (cena $r depois de Extras); abortado"; return 1; }
  C=("press circle 6" "wait 4")
  for j in $(seq 1 "$1"); do C+=("press right 4" "wait 0.7"); done
  C+=("shot menu_cenarios_extras")
  python3 ferramentas/ppsspp/cmd.py "$S" "${C[@]}" --prazo 60 > /dev/null || return 1
  echo "$(date +%T) sessão $S aberta (Cenários extras, heroína $1)"
}
abrir "$I0" || { encerrar; exit 1; }
for i in $(seq "$I0" "$I1"); do
  c=${CENAS[$i]}; tent=0
  while :; do
    [ -f "$BASE/PARAR_LOTE" ] && { echo "$(date +%T) PARAR_LOTE antes de $c"; encerrar; exit 0; }
    tent=$((tent + 1))
    r=$(python3 ferramentas/ppsspp/cmd.py "$S" "shot menu_$c" "press circle 6" "wait 5" "read 0x08B0B1E4 4" --prazo 40 | grep -o '"[0-9a-f]\{8\}"' | tr -d '"')
    if [ -z "$r" ]; then
      echo "$(date +%T) $c: leitura vazia (emulador sem resposta)"; ok=0
    else
      n=$((16#${r:0:2}))
      if [ "$n" != "${IDX[$i]}" ]; then echo "$(date +%T) $c: cena após ○ = $n (esperado ${IDX[$i]}) → bloqueada; pulando"; break; fi
      cp "$P/d2_jdai_${c#_}${SUF}.json" "$S/"
      python3 ferramentas/ppsspp/cmd.py "$S" "piloto $S/d2_jdai_${c#_}${SUF}.json" --prazo 2600 > "$S/piloto_${c#_}${SUF}.out" 2>&1
      OUT=$(tail -1 "$S/piloto_${c#_}${SUF}.out")
      echo "$(date +%T) $c (tentativa $tent, $(basename "$S")): $(echo "$OUT" | cut -c1-150) | capturas f_: $(ls "$S"/capturas/f_${c}_*_a.png 2>/dev/null | wc -l)"
      case "$OUT" in *'"parou": "titulo"'*) ok=1;; *) ok=0;; esac
    fi
    if [ $ok = 1 ]; then python3 ferramentas/ppsspp/cmd.py "$S" "wait 4" "shot volta_$c" --prazo 20 > /dev/null; [ "$i" -lt "$I1" ] && python3 ferramentas/ppsspp/cmd.py "$S" "press right 4" "wait 1" --prazo 20 > /dev/null; break; fi
    encerrar
    [ $tent -ge 3 ] && { echo "$(date +%T) $c falhou 3 vezes; parado"; exit 1; }
    abrir "$i" || { encerrar; exit 1; }
  done
done
encerrar
echo "$(date +%T) fim"

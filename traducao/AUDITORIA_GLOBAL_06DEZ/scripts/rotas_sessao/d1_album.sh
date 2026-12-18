#!/bin/bash
# Uso: d1_album.sh ISO SESSAO [--confirmar]      (11/12/2026)
# --confirmar: aperta ○ no aviso que o Álbum mostrar ao abrir (ex. 3213, CG completo), abre a última entrada no fim da grade e volta
#   com × até o menu (o jogo grava o sistema) — jogo normal; o cartão MUDA (o script mostra a diferença).
# Teste de função do Álbum do D1 no PPSSPP isolado, com o cartão como está (não muda o cartão: só abre Extras → Álbum e olha).
# Repete exatamente a navegação do s92 (09/12, testes/visuais/etapaE_09dez/s92_d1_album/log_comandos.txt): boot → título → menu →
# Extras → Álbum → 16 telas da grade (3 × → entre capturas). Depois monta a folha de contato SESSAO/grade/_folha.png.
# Conferir o cartão antes e depois (sha256) — o roteiro só lê.
cd /home/mike/Documentos/Oreimo || exit 1
ISO=$1; S=$2; CONF=$3
[ -f "$ISO" ] && [ -n "$S" ] || { echo "uso: $0 ISO SESSAO"; exit 2; }
[ -e "$S" ] && { echo "$S já existe"; exit 2; }
pgrep -x PPSSPPSDL > /dev/null && { echo "há um PPSSPP aberto; um teste por vez"; exit 98; }
C=build/ppsspp/config/ppsspp/PSP/SAVEDATA
mkdir -p "$S"
(cd "$C" && find . -type f | sort | xargs sha256sum) > "$S/cartao_antes.sha256" 2>/dev/null
ferramentas/ppsspp/rodar_ppsspp.sh "$ISO" ferramentas/ppsspp/cenarios/servidor_comandos.py "$S" > "$S/rodar.log" 2>&1 &
PID=$!
for i in $(seq 1 90); do [ -f "$S/PRONTO" ] && break; sleep 2; done
[ -f "$S/PRONTO" ] || { echo "sessão não ficou pronta"; kill $PID; exit 1; }
CMDS=("wait 10")
for i in 1 2 3 4 5; do CMDS+=("press start 6" "wait 3"); done
CMDS+=("shot titulo" "press start 6" "wait 3" "shot menu" "wait 2" "shot menu2" "press down 4" "wait 1" "press left 4" "wait 1"
       "press circle 6" "wait 4" "shot extras" "press circle 6" "wait 4" "shot album_0")
[ "$CONF" = "--confirmar" ] && CMDS+=("press circle 6" "wait 3" "shot aviso_1_ok" "press circle 6" "wait 3" "shot aviso_2_ok")   # 3213 + aviso do □/Conexão de dados (s97)
for g in $(seq -w 1 16); do CMDS+=("press right 4" "wait 0.6" "press right 4" "wait 0.6" "press right 4" "wait 1.2" "shot grade_$g"); done
# fim da grade: ○ abre a entrada sob o cursor; × volta à grade, × a Extras, × pergunta "Salvar os dados do sistema?" (cursor em Sim) → ○
[ "$CONF" = "--confirmar" ] && CMDS+=("press circle 6" "wait 4" "shot ultima_aberta" "press cross 6" "wait 3" "shot volta_1"
  "press cross 6" "wait 3" "shot volta_2" "press cross 6" "wait 3" "shot pergunta_salvar" "press circle 6" "wait 8" "shot salvo" "wait 5" "shot final")
CMDS+=("quit")
python3 ferramentas/ppsspp/cmd.py "$S" "${CMDS[@]}" --prazo 600 > "$S/cmd.out" 2>&1
for i in $(seq 1 30); do kill -0 $PID 2>/dev/null || break; sleep 2; done
mkdir -p "$S/grade" && cp "$S"/capturas/{album_*,aviso_*,grade_*,ultima_*,volta_*,pergunta_*,salvo,final}_a.png "$S/grade/" 2>/dev/null
python3 ferramentas/ppsspp/folha_contato.py "$S/grade" 4 > /dev/null 2>&1
(cd "$C" && find . -type f | sort | xargs sha256sum) > "$S/cartao_depois.sha256" 2>/dev/null
if cmp -s "$S/cartao_antes.sha256" "$S/cartao_depois.sha256"; then echo "cartão inalterado ($(wc -l < "$S/cartao_antes.sha256") arquivos)"; else echo "cartão MUDOU:"; diff "$S/cartao_antes.sha256" "$S/cartao_depois.sha256" | grep "^[<>]" | cut -c1-120; fi
echo "capturas: $S/capturas; folha: $(ls "$S"/grade/_folha*.png 2>/dev/null | tr '\n' ' ')"

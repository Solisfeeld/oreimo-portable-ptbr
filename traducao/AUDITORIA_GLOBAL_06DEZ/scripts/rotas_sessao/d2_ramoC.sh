#!/bin/bash
# Uso: d2_ramoC.sh ISO SESSAO      (11/12/2026)
# Tipo 104 do D2, prólogo _AKYO_0000A: Novo jogo em jogo normal, com o cartão como está (D1 com Álbum completo → ramo C esperado).
# 1) novo_jogo.sh; trava: a cena depois do ○ tem de ser 1 (_AKYO_0000A), senão aborta;
# 2) piloto planos_piloto/d2_ramoC_A_ate_janela215.json (modo pular; tutorial 166 Record 0; janela 215 Record 0 = SIM; para em 220);
# 3) piloto planos_piloto/d2_ramoC_B_observar.json (sem ○, modo auto; capturas f_ por caixa; para no bloco ≥ 305);
# 4) Histórico (△): captura da página e de 12 passos para cima; × fecha; quit SEM salvar;
# 5) sha256 do cartão antes/depois (cartao_antes.sha256 / cartao_depois.sha256) e diff.
# Só botões e leitura de RAM. Restaurar o cartão, se mudar: build/checkpoints/D1D2_11dez_album_completo_pos_conexao/.
cd /home/mike/Documentos/Oreimo || exit 1
ISO=$1; S=$2
P=traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/planos_piloto
D=build/ppsspp/config/ppsspp/PSP/SAVEDATA
mkdir -p "$S"
(cd $D && find . -type f | sort | xargs sha256sum) > "$S/cartao_antes.sha256"
ferramentas/ppsspp/rodar_ppsspp.sh "$ISO" ferramentas/ppsspp/cenarios/servidor_comandos.py "$S" > "$S/rodar.log" 2>&1 &
PID=$!
fim() {
  python3 ferramentas/ppsspp/cmd.py "$S" "quit" --prazo 20 > /dev/null 2>&1
  for k in $(seq 1 15); do kill -0 $PID 2>/dev/null || break; sleep 2; done
  kill -0 $PID 2>/dev/null && { echo "$(date +%T) emulador isolado não saiu; encerrando"; pkill -f "PPSSPPSDL --windowed $ISO"; sleep 5; }
  for p in $(pgrep -f "servidor_comandos.py --porta"); do kill "$p" 2>/dev/null; done
  wait $PID 2>/dev/null
  (cd $D && find . -type f | sort | xargs sha256sum) > "$S/cartao_depois.sha256"
  if diff -q "$S/cartao_antes.sha256" "$S/cartao_depois.sha256" > /dev/null; then echo "$(date +%T) cartão inalterado"
  else echo "$(date +%T) CARTÃO MUDOU:"; diff "$S/cartao_antes.sha256" "$S/cartao_depois.sha256" | grep '^>' ; fi
  echo "$(date +%T) $1"
}
bash traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao/novo_jogo.sh "$S" > "$S/carregar.out" 2>&1
r=$(python3 ferramentas/ppsspp/cmd.py "$S" "read 0x08B0B1E4 4" --prazo 20 | grep -o '"[0-9a-f]\{8\}"' | tail -1 | tr -d '"')
echo "$(date +%T) cena depois do Novo jogo: $r"
[ "$r" = "01000000" ] || { fim "abortado (cena $r, esperado 01000000 = _AKYO_0000A)"; exit 1; }
cp "$P/d2_ramoC_A_ate_janela215.json" "$P/d2_ramoC_B_observar.json" "$S/"
python3 ferramentas/ppsspp/cmd.py "$S" "piloto $S/d2_ramoC_A_ate_janela215.json" --prazo 950 > "$S/piloto_A.out" 2>&1
echo "$(date +%T) A: $(tail -1 "$S/piloto_A.out" | cut -c1-200)"
grep -q '"parou": "alvo"' "$S/piloto_A.out" || { fim "abortado (plano A não chegou ao alvo)"; exit 1; }
python3 ferramentas/ppsspp/cmd.py "$S" "piloto $S/d2_ramoC_B_observar.json" --prazo 950 > "$S/piloto_B.out" 2>&1
echo "$(date +%T) B: $(tail -1 "$S/piloto_B.out" | cut -c1-200) | capturas f_: $(ls "$S"/capturas/f__AKYO_0000A_*_a.png 2>/dev/null | wc -l)"
C=("press triangle 4" "wait 2.5" "shot hist_00")
for j in $(seq -w 1 12); do C+=("press up 4" "wait 0.8" "shot hist_$j"); done
C+=("press cross 4" "wait 1.5" "shot depois_historico")
python3 ferramentas/ppsspp/cmd.py "$S" "${C[@]}" --prazo 120 > "$S/historico.out" 2>&1
grep -E "^[0-9:]+ piloto|ramo|destino|parou" "$S/piloto_log.tsv" 2>/dev/null | tail -8
fim "fim"

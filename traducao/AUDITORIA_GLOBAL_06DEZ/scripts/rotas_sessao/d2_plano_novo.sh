#!/bin/bash
# Uso: d2_plano_novo.sh ROTEIROS.tsv FIM NOME      (12/12/2026; par do d1_plano_novo.sh para o D2; v2: margem 40 nas janelas estreitas)
# Gera planos_piloto/NOME.json para a EXP do D2: rotas_plano_piloto_08dez.py (--disco=2 --iso=EXP, oráculo e cena_addr do D2, com
# vídeos) → parâmetros do modelo rota7_EMAN_0029E_sem_oculos (parado_seg 2,5, parar_titulo, parar={}, pular, margem, max_seg,
# shot_cena) → shot_blocos do AG22 (caixas com texto ampliado em 3 linhas, só por medida) quando a rota passa pela cena.
# Confere: nº de ações, fim, nº de cenas esperadas, cena_addr.
cd /home/mike/Documentos/Oreimo || exit 1
ROT=$1; FIM=$2; NOME=$3
[ -f "$ROT" ] && [ -n "$FIM" ] && [ -n "$NOME" ] || { echo "uso: $0 ROTEIROS.tsv FIM NOME"; exit 2; }
A=traducao/AUDITORIA_GLOBAL_06DEZ/scripts; P=traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/planos_piloto
EXP=build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso
python3 $A/rotas_plano_piloto_08dez.py "$ROT" "$FIM" "$P/$NOME.json" --disco=2 --iso=$EXP --oraculo=0x08B0B1E8 --cena-addr 0x08B0B1E4 | tail -1 || exit 1
python3 - "$P" "$NOME" <<'PY'
import json, sys
P, nome = sys.argv[1], sys.argv[2]
ref = json.load(open(f"{P}/rota7_EMAN_0029E_sem_oculos.json", encoding="utf-8"))
f = f"{P}/{nome}.json"; n = json.load(open(f, encoding="utf-8"))
for k in ("parado_seg", "parar_titulo", "pular", "margem", "max_seg", "shot_cena", "oraculo", "cena_addr", "parar"):
    n[k] = ref[k]
# AG22 (AG22_altura_escala_07dez/LEIA-ME.md §3): blocos do OBJ PT da EXP do D2, ainda não vistos no jogo
AG22 = {"_CKUR_0017B": [84], "_GSEN_0016A": [58], "_FAYA_0030A": [130]}
sb = {c: b for c, b in AG22.items() if c in n["cenas_esperadas"]}
if sb:
    n["shot_blocos"] = sb
# 12/12 (s114): janela estreita (aceita o Record por ≤ 3 blocos, ex. @157 do prólogo, até @159) → o piloto solta o modo pular 40
# blocos antes (margem própria da ação); no s114 a janela @157 foi vista só em @165 com a margem 12 e o Record caiu na janela seguinte
estreitas = 0
for a in n["acoes"]:
    if a.get("janela_ate") is not None and int(a["janela_ate"]) - int(a["bloco"]) <= 3:
        a["margem"] = 40
        estreitas += 1
ok = n.get("cena_addr") == "0x08B0B1E4" and n.get("nomes")
json.dump(n, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{nome}: {len(n['acoes'])} ações, fim {n['fim']}, {len(n['cenas_esperadas'])} cenas, shot_blocos {sb or '-'}"
      + f", janelas estreitas {estreitas}" + ("" if ok else "; FALTA cena_addr/nomes"))
sys.exit(0 if ok else 1)
PY

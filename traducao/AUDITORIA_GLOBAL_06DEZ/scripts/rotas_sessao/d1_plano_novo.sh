#!/bin/bash
# Uso: d1_plano_novo.sh ROTEIROS.tsv FIM NOME      (11/12/2026)
# Gera planos_piloto/NOME.json para a EXP do D1 a partir de uma linha de roteiro (formato ROTAS_D1_ROTEIROS_*.tsv) em 3 passos:
# rotas_plano_piloto_08dez.py (--disco=1 --iso=EXP) → rotas_d1_completar_planos_08dez.py (vídeos) → parâmetros do modelo d1_17
# (parado_seg, shot_parado_seg 300, parar_titulo, parar={} etc.). Confere: nº de ações, fim, nº de cenas esperadas.
cd /home/mike/Documentos/Oreimo || exit 1
ROT=$1; FIM=$2; NOME=$3
[ -f "$ROT" ] && [ -n "$FIM" ] && [ -n "$NOME" ] || { echo "uso: $0 ROTEIROS.tsv FIM NOME"; exit 2; }
A=traducao/AUDITORIA_GLOBAL_06DEZ/scripts; P=traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/planos_piloto
EXP=build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso
python3 $A/rotas_plano_piloto_08dez.py "$ROT" "$FIM" "$P/$NOME.json" --disco=1 --iso=$EXP --oraculo=0x08B0D1E8 --cena-addr 0x08B0D1E4 | tail -1 || exit 1
python3 $A/rotas_d1_completar_planos_08dez.py - "$P/$NOME.json" | tail -1 || exit 1
python3 - "$P" "$NOME" <<'EOF'
import json, sys
P, nome = sys.argv[1], sys.argv[2]
ref = json.load(open(f"{P}/d1_17_FAYA_0110E.json", encoding="utf-8"))
f = f"{P}/{nome}.json"; n = json.load(open(f, encoding="utf-8"))
for k in ("parado_seg", "shot_parado_seg", "parar_titulo", "pular", "margem", "max_seg", "shot_cena", "oraculo", "cena_addr", "parar"):
    n[k] = ref[k]
falta = set(ref) - set(n)
json.dump(n, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{nome}: {len(n['acoes'])} ações, fim {n['fim']}, {len(n['cenas_esperadas'])} cenas" + (f"; CHAVES FALTANDO {falta}" if falta else ""))
sys.exit(1 if falta else 0)
EOF

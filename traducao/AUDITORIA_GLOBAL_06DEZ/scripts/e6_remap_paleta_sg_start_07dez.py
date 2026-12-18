#!/usr/bin/env python3
"""E6 (07/12/2026) — candidata EXPERIMENTAL para o P01 (traço abaixo de "pressione start"): reordena os índices da paleta do
sg_start.gim.gz (P8) para que os bytes de heap lidos pela GPU como "linha 40" (medidos na RAM, sessões s10/s11 da etapa D) caiam
o máximo possível em entradas transparentes. Nenhum texel muda de cor (RGBA de cada texel idêntico; só o número do índice muda).
Não resolve por completo (228 entradas visíveis > 172 índices livres fora dos 84 valores da linha 40) e depende do conteúdo do heap.

Uso: e6_remap_paleta_sg_start_07dez.py SG_START.gim DUMP_HEAP.bin SAIDA_DIR"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gim_estrutura import analisar  # noqa: E402

g = bytearray(Path(sys.argv[1]).read_bytes()); d = Path(sys.argv[2]).read_bytes(); out = Path(sys.argv[3])
e = analisar(bytes(g)); im, pl = e["img"], e["pal"]
assert im["fmt"] == 5 and pl["fmt"] == 3 and im["w"] == 128 and im["h"] == 40
px = bytes(g[im["px_ini"]:im["px_fim"]]); pal = bytes(g[pl["px_ini"]:pl["px_ini"] + 1024])
ent = [pal[i * 4:i * 4 + 4] for i in range(256)]
linha40 = [d[b * 128 + i] for b in range(8) for i in range(16)]  # P8 swizzle: bloco 16×8; linha 40 = 1ª linha da fileira 5
F = Counter(linha40)
U = sorted(set(px)); vis = [i for i in U if ent[i][3] > 0]; transp = [i for i in U if ent[i][3] == 0]
livres = [v for v in range(256) if v not in F]
forc = max(0, len(vis) - len(livres))
vis_ord = sorted(vis, key=lambda i: ent[i][3])          # as de menor alfa vão para os valores da linha 40
r_ord = sorted(F, key=lambda v: F[v])                    # valores menos frequentes primeiro
m = {i: v for i, v in zip(vis_ord[:forc], r_ord[:forc])}
m.update({i: v for i, v in zip(vis_ord[forc:], livres)})
resto = [v for v in r_ord[forc:]] + [v for v in livres[len(vis_ord) - forc:]]
for i in transp:
    m[i] = resto.pop()
novo = [b"\0\0\0\0"] * 256
for i, v in m.items():
    novo[v] = ent[i]
px2 = bytes(m[b] for b in px)
assert all(novo[m[b]] == ent[b] for b in set(px))  # RGBA de cada texel idêntico
g[im["px_ini"]:im["px_fim"]] = px2; g[pl["px_ini"]:pl["px_ini"] + 1024] = b"".join(novo)
out.mkdir(parents=True, exist_ok=True)
(out / "sg_start_CANDIDATA_E6_remap_paleta.gim").write_bytes(bytes(g))
antes = [ent[v][3] for v in linha40]; depois = [novo[v][3] for v in linha40]
rel = {"entrada_md5": hashlib.md5(Path(sys.argv[1]).read_bytes()).hexdigest(), "saida_md5": hashlib.md5(bytes(g)).hexdigest(),
       "indices_usados": len(U), "visiveis": len(vis), "valores_distintos_linha40": len(F), "indices_livres": len(livres),
       "visiveis_forcados_em_valores_da_linha40": forc,
       "alfa_linha40_antes": {"medio": round(sum(antes) / 128, 1), "max": max(antes), "n>0": sum(a > 0 for a in antes)},
       "alfa_linha40_depois": {"medio": round(sum(depois) / 128, 1), "max": max(depois), "n>0": sum(a > 0 for a in depois)},
       "pixels_indices": hashlib.md5(px2).hexdigest(), "paleta": hashlib.md5(b"".join(novo)).hexdigest()}
(out / "RELATORIO_remap.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1))
print(json.dumps(rel, ensure_ascii=False))

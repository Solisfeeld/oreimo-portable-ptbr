#!/usr/bin/env python3
"""G-11 (17/12) — avaliação do reaproveitamento DIRETO dos glifos do romaji JP no subtítulo PT (só medição; nada é gerado).
Para cada letra de "quebra-blocos troca-roupa": existe no JP? Se existe, qual instância JP tem a fase sub-pixel mais próxima da posição
da V4, e quanto a colagem em pixel inteiro desloca a letra (erro de espaçamento). Também mede quanto cada glifo JP divide colunas de
antisserrilhado com as vizinhas (contaminação ao recortar). Saída: AG/G11_BD_TBG_TIPOGRAFIA_17DEZ/reuso_glifos_jp.json."""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import g11_bd_tbg_v4_17dez as V4  # noqa: E402
import g11_tipografia_analise_17dez as G  # noqa: E402

jp = json.loads((G.OUT / "ajuste_letras_D2.json").read_text())["ss01"]["letras"]
inst = {}
for l in jp:
    inst.setdefault(l["letra"], []).append(l["x"])
_, pos = V4.posicoes()
linhas = []
for ch, x, _ in pos:
    if ch == " ":
        continue
    if ch not in inst:
        linhas.append(dict(letra=ch, no_jp=False)); continue
    best = min(((abs((x - xi) - round(x - xi)), xi) for xi in inst[ch]))
    linhas.append(dict(letra=ch, no_jp=True, x_v4=round(x, 3), instancia_jp_x=best[1], erro_posicao_px=round(best[0], 3)))
tem = [l for l in linhas if l["no_jp"]]; falta = [l["letra"] for l in linhas if not l["no_jp"]]
# contaminação: tinta das vizinhas dentro das colunas de cada letra JP (pelo ajuste)
cont = {}
for i, l in enumerate(jp):
    viz = [jp[k]["x"] for k in (i - 1, i + 1) if 0 <= k < len(jp)]
    cont[f'{l["letra"]}@{l["x"]}'] = round(min([abs(l["x"] - v) for v in viz]), 3)
res = dict(letras_total=len(linhas), com_glifo_jp=len(tem), sem_glifo_jp=len(falta), faltam=falta,
           erro_posicao_px=dict(medio=round(float(np.mean([l["erro_posicao_px"] for l in tem])), 3),
                                maximo=round(float(np.max([l["erro_posicao_px"] for l in tem])), 3)),
           rms_ajuste_V4_ao_JP_px=0.16, distancia_pen_vizinhas_jp=cont, detalhes=linhas)
(G.OUT / "reuso_glifos_jp.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
print({k: v for k, v in res.items() if k not in ("detalhes", "distancia_pen_vizinhas_jp")})
print([(l["letra"], l.get("erro_posicao_px")) for l in linhas])

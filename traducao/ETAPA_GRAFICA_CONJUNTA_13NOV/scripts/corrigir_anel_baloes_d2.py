#!/usr/bin/env python3
"""Etapa gráfica (13/11): balões de réplica do Disco 2 — contorno externo das letras verde em balão de borda laranja (G14).

  build/venv/bin/python corrigir_anel_baloes_d2.py

Causa: ferramentas/tukkomi.py (anel_verde) pinta o anel externo das letras que saem do balão com a cor fixa do Disco 1,
VERDE = (90,213,0). No Disco 2 a borda do balão JP é laranja (215,153,2) e o anel das letras JP tem essa mesma cor.

Correção (só a camada de cor; letras pretas, contorno branco, tamanho, posição e alfa não mudam):
  * a arte dos balões é a mesma nos dois discos, só recolorida — comparando pixel a pixel o molde JP do Disco 1 com o do
    Disco 2 (mesma forma), cada tom de verde tem o seu laranja: (90,213,0)→(215,153,2), (132,224,64)→(255,191,33),
    (173,234,127)→(255,211,106)… (_trabalho/v8/mapa_verde_laranja.pkl, 85 tons). Os tons são misturas do verde com
    branco (fração s = antisserrilhado contra o contorno branco); a tabela vira uma curva s → laranja;
  * cada pixel esverdeado do PT (G > R+8 e G > B+8) que NÃO é idêntico ao JP é decomposto em t·(verde + s·(branco − verde)) e repintado como
    t·laranja(s); o alfa é mantido. Nenhum outro pixel muda (conferido). O número de cores não aumenta (a troca é uma
    função da cor), então a imagem continua cabendo na paleta P8.
Entrada: PNG PT da candidata F14 (_trabalho/png/d2/pt). Saída: RECURSOS_CORRIGIDOS/imagens/baloes_d2_anel/<recurso>_v1.png
e _trabalho/correcao_anel_d2.tsv.
"""
import csv
import glob
import pickle
from pathlib import Path

import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
G = np.array([90.0, 213.0, 0.0])


def curva():
    mapa = pickle.load(open(E / "_trabalho/v8/mapa_verde_laranja.pkl", "rb"))
    pts = {}
    for c1, c2 in mapa.items():
        c1 = np.array(c1, float)
        u = c1[2] / 255
        t = (c1[0] - 165 * u) / 90
        if 0.97 <= t <= 1.03 and abs(213 * t + 42 * u - c1[1]) <= 4:      # tom na reta verde→branco, sem escurecimento
            pts.setdefault(round(u / t, 3), []).append(c2)
    ss = sorted(pts)
    cs = np.array([np.median(np.array(pts[s]), 0) for s in ss])
    ss, cs = np.array(ss + [1.0]), np.vstack([cs, [255, 255, 255]])
    return lambda s: np.stack([np.interp(s, ss, cs[:, k]) for k in range(3)], -1)


def main():
    lar = curva()
    print("curva s → laranja:", [(s, tuple(int(v) for v in lar(np.array([s]))[0].round())) for s in (0, 0.1, 0.25, 0.5, 0.75)])
    saida = E / "RECURSOS_CORRIGIDOS/imagens/baloes_d2_anel"
    saida.mkdir(parents=True, exist_ok=True)
    lin = []
    for r in csv.DictReader(open(E / "INVENTARIO_DISCO2.tsv", encoding="utf-8"), delimiter="\t"):
        if r["pt_altera"] != "sim" or "balão de réplica" not in r["tipo"]:
            continue
        p = np.array(Image.open(E / r["png_pt"]).convert("RGBA"))
        c = p[..., :3].astype(float)
        j = np.array(Image.open(E / r["png_jp"]).convert("RGBA"))
        verde = (c[..., 1] > c[..., 0] + 8) & (c[..., 1] > c[..., 2] + 8) & (p[..., 3] > 0)
        verde &= ~(p == j).all(2)          # 3 pixels esverdeados quase transparentes do ícone □ são arte JP: ficam como estão
        n = int(verde.sum())
        o = p.copy()
        if n:
            v = c[verde]
            u = v[:, 2] / 255
            t = np.clip((v[:, 0] - 165 * u) / 90, 0.05, 1.2)
            s = np.clip(u / t, 0, 1)
            o[verde, :3] = np.clip(lar(s) * t[:, None], 0, 255).round().astype(np.uint8)
            Image.fromarray(o, "RGBA").save(saida / f"{r['recurso'].replace('.gim', '')}_v1.png")
        resto = o[..., :3].astype(int)
        sobra = int(((resto[..., 1] > resto[..., 0] + 8) & (resto[..., 1] > resto[..., 2] + 8) & (o[..., 3] > 0) & ~(o == j).all(2)).sum())
        lin.append({"recurso": r["recurso"], "pixels_verdes_no_PT": n, "pixels_repintados": int((o != p).any(2).sum()),
                    "alfa_alterado_px": int((o[..., 3] != p[..., 3]).sum()), "verde_restante_px": sobra,
                    "cores_antes": len(np.unique(p.reshape(-1, 4), axis=0)), "cores_depois": len(np.unique(o.reshape(-1, 4), axis=0)),
                    "saida": f"RECURSOS_CORRIGIDOS/imagens/baloes_d2_anel/{r['recurso'].replace('.gim', '')}_v1.png" if n else "(sem verde: não muda)"})
    with open(E / "_trabalho/correcao_anel_d2.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lin[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(lin)
    com = [x for x in lin if x["pixels_verdes_no_PT"]]
    print(len(lin), "balões do Disco 2;", len(com), "com verde → corrigidos;", "pixels repintados (mín/mediana/máx):",
          min(x["pixels_repintados"] for x in com), int(np.median([x["pixels_repintados"] for x in com])), max(x["pixels_repintados"] for x in com))
    print("alfa alterado:", sum(x["alfa_alterado_px"] for x in lin), "| verde restante:", sum(x["verde_restante_px"] for x in lin),
          "| máx. de cores depois:", max(x["cores_depois"] for x in lin))


if __name__ == "__main__":
    main()

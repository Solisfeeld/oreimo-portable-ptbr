#!/usr/bin/env python3
"""Etapa gráfica (13/11): balões de réplica — transição dura no miolo branco (G13). Alternativa corrigida, cópia isolada.

  build/venv/bin/python corrigir_degrade_baloes.py

Achado: no JP o miolo branco do balão fica mais translúcido de cima para baixo de forma contínua (alfa 255 → 176 no
oval, ~45 níveis, um a cada 1–2 linhas). No PT o mesmo miolo tem 5–8 níveis (249 / 246 / 208 / 183…): faixas chapadas
com degraus visíveis em y ≈ 70 e y ≈ 91. O defeito vem do molde limpo usado na edição (posterizado), nos dois discos.

Correção (só a transparência do miolo; forma, borda, texto, anel, tamanho e posição não mudam):
  * referência = molde JP de cada forma e disco (mediana dos JP fora do texto: _trabalho/modelos_balao/forma_NN_discoD.png);
    onde todo JP tem texto (meio do balão) usa-se a mediana da linha — longe das bordas o alfa JP só depende da linha;
  * nível PT de cada pixel = molde PT (mediana dos PT fora do texto), idem;
  * em cada pixel BRANCO do miolo (R,G,B ≥ 245): cobertura = (alfa − nível PT) / (255 − nível PT) — 0 no miolo puro,
    1 no contorno branco opaco das letras, intermediário no antisserrilhado; novo alfa = alfa JP + cobertura·(255 − alfa JP).
Entrada: Disco 1 = PT da candidata da retomada; Disco 2 = PT da F14 já com o anel laranja (baloes_d2_anel) quando houver.
Saída: RECURSOS_CORRIGIDOS/imagens/baloes_degrade/dN/<recurso>_v1.png e _trabalho/correcao_degrade_baloes.tsv.
"""
import csv
import glob
from pathlib import Path

import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")


def completo(m):
    """alfa do molde no miolo branco, com as lacunas (zona sempre coberta por texto) preenchidas pela mediana da linha"""
    a = m[..., 3].astype(float)
    miolo = (m[..., 3] > 100) & (m[..., :3].min(2) >= 250)
    reg = np.zeros(a.shape, bool)
    out = a.copy()
    for y in range(a.shape[0]):
        xs = np.where(miolo[y])[0]
        if len(xs) < 20:
            continue
        x0, x1 = xs.min(), xs.max()
        reg[y, x0:x1 + 1] = True
        # mediana da faixa central da linha (longe das bordas)
        c = xs[(xs > x0 + 12) & (xs < x1 - 12)]
        med = np.median(a[y, c]) if len(c) else np.median(a[y, xs])
        falta = reg[y] & ~miolo[y] & (m[y, :, 3] == 0)          # sem dado no molde
        out[y, falta] = med
    return out, reg


def main():
    aud = {(o["disco"], o["recurso"]): int(o["forma"]) for o in
           csv.DictReader(open(E / "_trabalho/auditoria_baloes_modelo.tsv", encoding="utf-8"), delimiter="\t")}
    mod = {}
    for d in "12":
        for f in (0, 1):
            mj = np.array(Image.open(E / f"_trabalho/modelos_balao/forma_{f:02d}_disco{d}.png").convert("RGBA")).astype(int)
            mp = np.array(Image.open(E / f"_trabalho/modelos_balao/forma_{f:02d}_disco{d}_PT.png").convert("RGBA")).astype(int)
            aj, rj = completo(mj)
            ap, rp = completo(mp)
            mod[d, f] = (aj, ap, rj & rp)
    lin = []
    for (d, rec), f in sorted(aud.items()):
        nome = rec.replace(".gim", "")
        anel = E / f"RECURSOS_CORRIGIDOS/imagens/baloes_d2_anel/{nome}_v1.png"
        ent = anel if (d == "2" and anel.exists()) else Path(glob.glob(str(E / f"_trabalho/png/d{d}/pt/*{rec}.png"))[0])
        p = np.array(Image.open(ent).convert("RGBA"))
        aj, ap, reg = mod[d, f]
        al = p[..., 3].astype(float)
        branco = (p[..., :3].min(2) >= 245) & reg & (al >= 100)
        cov = np.clip((al - ap) / np.maximum(255 - ap, 1), 0, 1)
        novo = np.clip(aj + cov * (255 - aj), 0, 255).round().astype(np.uint8)
        o = p.copy()
        o[branco, 3] = novo[branco]
        saida = E / f"RECURSOS_CORRIGIDOS/imagens/baloes_degrade/d{d}"
        saida.mkdir(parents=True, exist_ok=True)
        Image.fromarray(o, "RGBA").save(saida / f"{nome}_v1.png")
        # níveis de alfa do miolo puro (cobertura 0) antes e depois, numa coluna de pixels sem texto
        puro = branco & (cov < 0.02)
        lin.append({"disco": d, "recurso": rec, "forma": f, "entrada": ent.name, "pixels_alterados": int((o != p).any(2).sum()),
                    "rgb_alterado_px": int((o[..., :3] != p[..., :3]).any(2).sum()),
                    "silhueta_alterada_px": int(((o[..., 3] >= 128) != (p[..., 3] >= 128)).sum()),
                    "niveis_alfa_miolo_antes": len(np.unique(p[puro, 3])), "niveis_alfa_miolo_depois": len(np.unique(o[puro, 3])),
                    "cores_antes": len(np.unique(p.reshape(-1, 4), axis=0)), "cores_depois": len(np.unique(o.reshape(-1, 4), axis=0))})
    with open(E / "_trabalho/correcao_degrade_baloes.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(lin[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(lin)
    for d in "12":
        l = [x for x in lin if x["disco"] == d]
        print(f"Disco {d}: {len(l)} balões | pixels alterados (mediana) {int(np.median([x['pixels_alterados'] for x in l]))} | RGB alterado: "
              f"{sum(x['rgb_alterado_px'] for x in l)} | silhueta alterada: {sum(x['silhueta_alterada_px'] for x in l)} | níveis de alfa no miolo: "
              f"{int(np.median([x['niveis_alfa_miolo_antes'] for x in l]))} → {int(np.median([x['niveis_alfa_miolo_depois'] for x in l]))} | "
              f"cores: máx antes {max(x['cores_antes'] for x in l)}, máx depois {max(x['cores_depois'] for x in l)}, acima de 256: {sum(x['cores_depois'] > 256 for x in l)}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Etapa gráfica (13/11): balão de réplica com um TEXTO PROPOSTO (revisão de tradução), em cópia isolada.

  build/venv/bin/python propor_balao_texto.py IMAGEM "texto novo" SAIDA.png        (só Disco 2, forma oval ou espinhos)

Usa o desenho oficial dos balões SEM alterá-lo (tukkomi.limpar + tukkomi.desenhar_linha: fonte, 25 px, 1 linha, centro
no □ — decisões do Mike de 30/10) e aplica por cima as duas correções desta etapa: anel na cor da borda (G14) e
transparência do miolo como no JP (G13). As cores vão à paleta do balão corrigido atual (P8, sem reconversão).
O cache de moldes do gerador é desviado para uma cópia em _trabalho/tukkomi_copia (nada é escrito fora desta pasta).
"""
import csv
import glob
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

P = Path("/home/mike/Documentos/Oreimo")
E = P / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
sys.path.insert(0, str(P / "ferramentas"))
sys.path.insert(0, str(E / "scripts"))
import tukkomi  # noqa: E402
import corrigir_anel_baloes_d2 as anel  # noqa: E402
import corrigir_degrade_baloes as deg  # noqa: E402


def main(imagem, texto, saida):
    jp = Image.open(glob.glob(str(E / f"_trabalho/png/d2/jp/*{imagem}.gim.png"))[0]).convert("RGBA")
    # o gerador grava o ajuste do molde num cache; aqui ele é desviado para uma CÓPIA em _trabalho/tukkomi_copia
    # (moldes + cache copiados de build/imagens/tukkomi), para nada ser escrito fora desta pasta
    tukkomi.DIR = E / "_trabalho/tukkomi_copia"
    tukkomi._MOLDES = None
    base, _ = tukkomi.limpar(jp)
    p = np.array(tukkomi.desenhar_linha(base, texto, jp))
    # G14: anel verde -> laranja da arte JP
    c = p[..., :3].astype(float)
    verde = (c[..., 1] > c[..., 0] + 8) & (c[..., 1] > c[..., 2] + 8) & (p[..., 3] > 0) & ~(p == np.array(jp)).all(2)
    v = c[verde]
    u = v[:, 2] / 255
    t = np.clip((v[:, 0] - 165 * u) / 90, 0.05, 1.2)
    p[verde, :3] = np.clip(anel.curva()(np.clip(u / t, 0, 1)) * t[:, None], 0, 255).round().astype(np.uint8)
    # G13: transparência do miolo pelo molde JP
    forma = {o["recurso"]: int(o["forma"]) for o in csv.DictReader(open(E / "_trabalho/auditoria_baloes_modelo.tsv", encoding="utf-8"), delimiter="\t")
             if o["disco"] == "2"}[imagem + ".gim"]
    mj = np.array(Image.open(E / f"_trabalho/modelos_balao/forma_{forma:02d}_disco2.png").convert("RGBA")).astype(int)
    mp = np.array(Image.open(E / f"_trabalho/modelos_balao/forma_{forma:02d}_disco2_PT.png").convert("RGBA")).astype(int)
    (aj, rj), (ap, rp) = deg.completo(mj), deg.completo(mp)
    al = p[..., 3].astype(float)
    branco = (p[..., :3].min(2) >= 245) & rj & rp & (al >= 100)
    cov = np.clip((al - ap) / np.maximum(255 - ap, 1), 0, 1)
    p[branco, 3] = np.clip(aj + cov * (255 - aj), 0, 255).round().astype(np.uint8)[branco]
    # paleta do balão corrigido atual
    ref = np.array(Image.open(E / f"RECURSOS_CORRIGIDOS/imagens/baloes_degrade/d2/{imagem}_v1.png").convert("RGBA"))
    pal = np.unique(ref.reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    flat = p.reshape(-1, 4).astype(float)
    un, inv = np.unique(flat, axis=0, return_inverse=True)
    idx = ((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    o = pal[idx][inv.ravel()].reshape(p.shape).astype(np.uint8)
    Image.fromarray(o, "RGBA").save(saida)
    ink = (o[..., :3].max(2) < 70) & (o[..., 3] > 200)
    xs = np.where(ink.any(0))[0]
    print(f"{saida}: “{texto}” — tinta preta x {xs.min()}–{xs.max()} ({xs.max() - xs.min() + 1} px de 512); cores {len(np.unique(o.reshape(-1, 4), axis=0))}; "
          f"erro médio da paleta {np.abs(o.astype(int) - p.astype(int)).mean():.2f}")


if __name__ == "__main__":
    main(*sys.argv[1:4])

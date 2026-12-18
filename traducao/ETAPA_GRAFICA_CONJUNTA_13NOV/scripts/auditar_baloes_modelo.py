#!/usr/bin/env python3
"""Etapa gráfica (13/11): integridade da silhueta dos balões de réplica (TK* do Disco 1, *_T[ABC] do Disco 2), incluindo
as partes do balão que no JP ficam ESCONDIDAS atrás do texto (pontas, saliências) — pedido do Mike de 13/11.

  build/venv/bin/python auditar_baloes_modelo.py

Método (sem redesenhar nada):
  1. os balões usam poucas formas repetidas (elipse, explosão…). Agrupam-se os balões JP pela silhueta das faixas onde
     quase nunca há texto (linhas 0–40 e 96–127);
  2. para cada forma, o MODELO é a mediana do alfa (e da cor) dos JP do grupo, contando em cada pixel só as imagens em
     que ele NÃO é texto (texto = preto do miolo das letras dilatado 7 px, o que cobre o contorno branco e o brilho):
     como o texto muda de imagem para imagem, isso revela a forma inteira, inclusive o que cada texto JP escondia;
     pixels com menos de 3 amostras sem texto ficam fora do teste (coluna modelo_sem_dado_px);
  3. cada PT é comparado com o modelo da sua forma:
       falta  = modelo opaco (alfa ≥ 200) e PT quase transparente (alfa < 100) — pedaço comido/cortado (texto só soma
                opacidade, então isto nunca é efeito do texto);
       sobra  = PT opaco (≥ 200) onde o modelo é transparente (< 30), fora da zona do texto PT (preto dilatado 7 px) —
                resto de texto JP ou silhueta inventada;
  4. o mesmo teste é aplicado a cada JP (controle: deve dar ~0, o que valida o modelo).
Grava _trabalho/auditoria_baloes_modelo.tsv e _trabalho/modelos_balao/forma_NN.png (modelo de cada forma).
"""
import csv
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")


def zona_texto(a):
    preto = ((a[..., :3].astype(int).max(2) < 70) & (a[..., 3] > 200)).astype(np.uint8)
    return cv2.dilate(preto, np.ones((15, 15), np.uint8)) > 0


def main():
    itens = []
    for d in "12":
        for r in csv.DictReader(open(E / f"INVENTARIO_DISCO{d}.tsv", encoding="utf-8"), delimiter="\t"):
            if r["pt_altera"] == "sim" and "balão de réplica" in r["tipo"]:
                j = np.array(Image.open(E / r["png_jp"]).convert("RGBA"))
                p = np.array(Image.open(E / r["png_pt"]).convert("RGBA"))
                if j.shape == p.shape:
                    itens.append((d, r["recurso"], j, p))
    faixa = lambda a: np.concatenate([a[:40, :, 3] >= 128, a[96:, :, 3] >= 128]).ravel()
    grupos = []                                  # [assinatura, [índices]]
    for i, (_, _, j, _) in enumerate(itens):
        s = faixa(j)
        for g in grupos:
            if g[0].shape == s.shape and int((g[0] != s).sum()) < 250:
                g[1].append(i); break
        else:
            grupos.append([s, [i]])
    (E / "_trabalho/modelos_balao").mkdir(parents=True, exist_ok=True)
    out = []
    for n, (_, idx) in enumerate(sorted(grupos, key=lambda g: -len(g[1]))):
        pilha = np.stack([itens[i][2] for i in idx]).astype(np.float32)
        txt = np.stack([zona_texto(itens[i][2]) for i in idx])
        pilha[txt] = np.nan
        validos = (~txt).sum(0)
        with np.errstate(all="ignore"):
            modelo = np.nanmedian(pilha, axis=0)
        modelo[validos < 3] = 0
        sem_dado = validos < 3
        Image.fromarray(modelo.round().astype(np.uint8), "RGBA").save(E / f"_trabalho/modelos_balao/forma_{n:02d}_{len(idx)}balões.png")
        ma = modelo[..., 3]
        for i in idx:
            d, nome, j, p = itens[i]
            lin = {"disco": d, "recurso": nome, "forma": n, "baloes_na_forma": len(idx), "modelo_sem_dado_px": int(sem_dado.sum())}
            for rot, a in (("jp", j), ("pt", p)):
                al = a[..., 3].astype(int)
                falta = (ma >= 200) & (al < 100) & ~sem_dado
                texto = zona_texto(a)
                sobra = (al >= 200) & (ma < 30) & ~texto & ~sem_dado
                ys, xs = np.where(falta)
                lin[f"{rot}_falta_px"] = int(falta.sum())
                lin[f"{rot}_falta_bbox"] = f"{xs.min()},{ys.min()}–{xs.max()},{ys.max()}" if len(xs) else ""
                ys, xs = np.where(sobra)
                lin[f"{rot}_sobra_px"] = int(sobra.sum())
                lin[f"{rot}_sobra_bbox"] = f"{xs.min()},{ys.min()}–{xs.max()},{ys.max()}" if len(xs) else ""
            out.append(lin)
    with open(E / "_trabalho/auditoria_baloes_modelo.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)
    print(len(itens), "balões;", len(grupos), "formas:", sorted((len(g[1]) for g in grupos), reverse=True))
    for rot in ("jp", "pt"):
        print(rot, "| falta > 0:", sum(1 for o in out if o[f"{rot}_falta_px"] > 0), "(máx", max(o[f"{rot}_falta_px"] for o in out), ")",
              "| sobra > 0:", sum(1 for o in out if o[f"{rot}_sobra_px"] > 0), "(máx", max(o[f"{rot}_sobra_px"] for o in out), ")")
    for o in sorted(out, key=lambda o: -(o["pt_falta_px"] + o["pt_sobra_px"]))[:15]:
        print(o)


if __name__ == "__main__":
    main()

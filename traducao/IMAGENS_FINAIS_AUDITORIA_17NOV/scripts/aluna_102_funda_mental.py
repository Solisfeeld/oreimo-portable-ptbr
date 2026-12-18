#!/usr/bin/env python3
"""ORN102 — candidata EXPERIMENTAL: marca d'água "FUNDA / MENTAL" (duas linhas) no padrão exato de "ENSINO / MÉDIO" do ORN103.
Pedido do Mike (18/11). Não sobrescreve nada: grava em candidatas/d2/records/aluna_en/experimental/.
  * texto principal, spray e brilho: as camadas já gravadas do ORN102 (camada_texto_102.npy, spray_EN102.npy, brilho do
    validacao_EN.json) — sem alteração;
  * marca: parâmetros da marca ENSINO / MÉDIO (medidas.json → 103): versal, wdth, peso, espaço entre letras e as mesmas
    posições verticais (topo da 1ª linha e topo da 2ª); cada palavra centrada em x = 64, largura natural, sem esticar;
  * transparência: a mesma regra do 103 (letras vazadas: alfa min(f, spray/2)), com o f medido no EN 102.
  build/venv/bin/python aluna_102_funda_mental.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

import aluna_en as M

N = M.SAI; X = N / "experimental"


def main():
    X.mkdir(exist_ok=True)
    med = json.load(open(N / "medidas.json")); val = json.load(open(N / "validacao_EN.json"))
    p = json.load(open(N / "_rodada7_103_padrao_fundamental" / "medidas.json"))["103"]["marca_dagua"]   # padrão ENSINO/MÉDIO da rodada 7
    cap, wd, wg, tr = p["versal_px"], p["largura_wdth"], float(p["peso"]), p["espaco_entre_letras"]
    topos = [l["topo"] for l in p["linhas"]]
    d = M.decompor(102)
    F = np.load(N / "spray_EN102.npy"); tc = np.load(N / "camada_texto_102.npy")
    gl = val["102"]["brilho"]; f = val["102"]["marca_EN"]["alfa_constante_letras"] / 255
    Mw = np.zeros((128, 128), np.float32); geo = []
    for txt, yt in zip(("FUNDA", "MENTAL"), topos):
        _, l, r, _ = M.tinta(txt, wd, wg, cap, tr, k=4); w = (r - l) / 4
        Mw = np.maximum(Mw, M.marca(txt, [cap, 64.0 - w / 2, yt, tr, wd, 1.0, wg], k=M.K))
        geo.append(dict(palavra=txt, topo=round(yt, 2), base=round(yt + cap, 2), x=[round(64 - w / 2, 1), round(64 + w / 2, 1)], largura=round(w, 1)))
    out = M.compor(d, F, f, Mw, tc, gl, vazada=True)
    out[d["a"][..., 3] == 0] = (255, 255, 255, 0)
    q = M.p8(out)
    Image.fromarray(q, "RGBA").save(X / "ORN102_FUNDA_MENTAL_ornament.png")
    np.save(X / "camada_marca_102_FUNDA_MENTAL.npy", Mw)
    info = dict(origem="experimental — padrão da marca ENSINO / MÉDIO do ORN103", versal_px=cap, largura_wdth=wd, peso=wg, espaco_entre_letras=tr,
                linhas=geo, transparencia="min(f, spray/2) como no 103; f do EN 102 = %.1f" % (f * 255), cores=int(len(np.unique(q.reshape(-1, 4), axis=0))))
    json.dump(info, open(X / "medidas_FUNDA_MENTAL.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Etapa gráfica (lote 8, G18): botões do minijogo bd_tmenu (Iniciar/Ajuda/Sair) e bd_pmenu (Continuar/Personagens/
Título/Próximo/Repetir) dos dois discos — cópia isolada.

  build/venv/bin/python refazer_menus_bloco.py DISCO PASTA_SAIDA [--fonte-tmenu extra|preto]

Medido (JP × candidata):
  * cor do texto selecionado: Disco 1 JP (90,213,0) nos dois menus; a candidata usava as constantes VERDE (110,205,25)
    e VERDE_EN (103,216,20) do gerador → saía (108,202,24) e (103,216,20). Disco 2 JP (241,158,194); candidata
    (240,157,193). Branco: JP 255; candidata 252 (bd_tmenu) e 254 com alfa 253 no pincel do bd_pmenu (quantização
    final do construtor);
  * peso (bd_tmenu): o inglês do JP ("Start/Help/Exit", maiúsculas de 14 px) tem hastes de 4 px (Disco 1) e 3–4 px
    (Disco 2); a palavra PT (Barlow Condensed Black, maiúsculas de ~17 px) tinha 5 px no Disco 1 e 4–5 no Disco 2 →
    Barlow Condensed ExtraBold (mesma família, um peso abaixo), mesmo corpo, rotação e posição;
  * bd_pmenu: tipografia pedida pelo Mike em 31/10 (Anton 16, maiúsculas de 14 px como o inglês) — hastes 3–4 px, já
    no peso do JP; só as cores mudam.
Os geradores aprovados (imagens_texto.menus_bloco; no Disco 2 disco2_imagens._gerador_disco1 + _verde_para) rodam
sem alteração de código: só as constantes de cor (e a fonte do bd_tmenu) são trocadas nesta execução, em memória.
Saída: cores levadas à paleta do JP do disco (pré-multiplicado, vizinho mais próximo), ≤ 256 cores.
"""
import argparse
import contextlib
import glob
import io
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo")
E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
sys.path.insert(0, str(ROOT / "ferramentas"))
VERDE_JP = (90, 213, 0)
ROSA_JP = (241, 158, 194)


def na_paleta(im, jp):
    o = np.array(im.convert("RGBA")).astype(float)
    pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    flat = o.reshape(-1, 4)
    un, inv = np.unique(flat, axis=0, return_inverse=True)
    idx = ((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    r = pal[idx][inv.ravel()].reshape(o.shape).astype(np.uint8)
    r[r[..., 3] == 0] = 0
    return Image.fromarray(r, "RGBA")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("disco"); ap.add_argument("saida")
    ap.add_argument("--fonte-tmenu", default="extra", choices=["extra", "preto"])
    a = ap.parse_args()
    import arte_texto as at
    import imagens_texto as it
    preto, extra = at.FONTES["cond_preto"], at.FONTES["cond_extra"]
    if a.fonte_tmenu == "extra":
        # mesmo corpo da candidata: o tamanho é calculado com a Black (como antes) e o texto desenhado com a ExtraBold
        orig = at.ajustar

        def ajustar(*args, **kw):
            at.FONTES["cond_preto"] = preto; at._CACHE.clear()
            try:
                return orig(*args, **kw)
            finally:
                at.FONTES["cond_preto"] = extra; at._CACHE.clear()
        at.ajustar = ajustar
        at.FONTES["cond_preto"] = extra
    it.VERDE = VERDE_JP + (255,)
    it.VERDE_EN = VERDE_JP
    if a.disco == "1":
        with contextlib.redirect_stdout(io.StringIO()):
            menus = it.menus_bloco()
        out = {n: menus[n] for n in ("bd_tmenu.gim", "bd_pmenu.gim")}
    else:
        import disco2_imagens as d2
        menus = d2._gerador_disco1("menus_bloco")
        t = np.array(menus["bd_tmenu.gim"]); p = np.array(menus["bd_pmenu.gim"])
        out = {"bd_tmenu.gim": Image.fromarray(d2._verde_para(t, (128, 256), ROSA_JP, it.VERDE), "RGBA"),
               "bd_pmenu.gim": Image.fromarray(d2._verde_para(p, (128, 256), ROSA_JP, it.VERDE_EN, (255, 255, 255)), "RGBA")}
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    for n, im in out.items():
        jp = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d{a.disco}/jp/*__{n}.png"))[0]).convert("RGBA"))
        r = na_paleta(im, jp)
        nome = f"d{a.disco}_{n[:-4]}_v1.png"
        r.save(sai / nome)
        print(nome, "cores:", len(np.unique(np.array(r).reshape(-1, 4), axis=0)))


if __name__ == "__main__":
    main()

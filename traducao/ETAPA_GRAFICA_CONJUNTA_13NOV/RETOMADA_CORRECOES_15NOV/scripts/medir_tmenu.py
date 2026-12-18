#!/usr/bin/env python3
"""Retomada 16/11 — botões Iniciar/Ajuda/Sair (bd_tmenu.gim, 256×168: coluna esquerda branca, direita colorida; 3 linhas
de 56 px). Mede, em cada botão de cada versão (só leitura):
  * texto (pixels claros/coloridos): caixa, largura; ângulo da LINHA DE BASE (reta pelos pés das colunas do texto
    principal, mínimos quadrados robustos) e eixo principal (momentos);
  * mancha preta: caixa; ângulo do eixo principal (momentos) e das bordas de cima e de baixo (reta pelos topos/pés das
    colunas da mancha, sem os 15 % das pontas);
  * no JP, o texto principal (katakana) separado da legenda inglesa pela linha de menor tinta.
  medir_tmenu.py SAIDA.tsv ROTULO=PNG ..."""
import sys
import cv2
import numpy as np
from PIL import Image


def reta(xs, ys):
    """inclinação (graus; positivo = sobe para a direita) por mínimos quadrados com 2 rodadas de rejeição"""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    m = np.ones(len(xs), bool)
    for _ in range(3):
        p = np.polyfit(xs[m], ys[m], 1)
        r = ys - np.polyval(p, xs)
        s = np.std(r[m]) + 1e-6
        m = np.abs(r) < 2 * s
    return float(-np.degrees(np.arctan(p[0])))


def eixo(mask):
    ys, xs = np.nonzero(mask)
    x, y = xs - xs.mean(), ys - ys.mean()
    cov = np.cov(np.vstack([x, y]))
    w, v = np.linalg.eigh(cov)
    d = v[:, np.argmax(w)]
    ang = np.degrees(np.arctan2(-d[1], d[0]))
    if ang > 90: ang -= 180
    if ang < -90: ang += 180
    return float(ang)


def medir(arq, rot):
    a = np.array(Image.open(arq).convert("RGBA")).astype(float)
    rgb, al = a[..., :3], a[..., 3] / 255
    lum = rgb.mean(-1)
    sat = rgb.max(-1) - rgb.min(-1)
    texto = (al > 0.5) & ((lum > 150) | (sat > 70))
    preto = (al > 0.5) & (lum < 60)
    out = []
    for col, nome_col in ((0, "branco"), (1, "cor")):
        for lin, nome in enumerate(("Iniciar/スタート", "Ajuda/ヘルプ", "Sair/やめる")):
            x0, y0 = col * 128, lin * 56
            T = texto[y0:y0 + 56, x0:x0 + 128].copy(); P = preto[y0:y0 + 56, x0:x0 + 128] | T
            n, lab, st, _ = cv2.connectedComponentsWithStats(T.astype(np.uint8), 8)
            T = np.isin(lab, [i for i in range(1, n) if st[i, 4] >= 4])
            ys, xs = np.nonzero(T)
            if rot.startswith("JP"):
                # katakana em cima, legenda inglesa embaixo: corta na linha de menor tinta entre as duas
                prof = T.sum(1); r = np.nonzero(prof)[0]
                meio = r.min() + 8 + int(np.argmin(prof[r.min() + 8: r.max() - 6]))
                Tp = T.copy(); Tp[meio:] = False
            else:
                Tp = T
            ys, xs = np.nonzero(Tp)
            tx0, tx1, ty0, ty1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
            pes_x, pes_y = [], []
            for x in range(tx0, tx1):
                c = np.nonzero(Tp[:, x])[0]
                if len(c): pes_x.append(x); pes_y.append(c.max())
            ang_base = reta(pes_x, pes_y)
            ys2, xs2 = np.nonzero(P)
            bx0, bx1 = xs2.min(), xs2.max() + 1
            topo_x, topo_y, pe_y = [], [], []
            for x in range(int(bx0 + 0.15 * (bx1 - bx0)), int(bx1 - 0.15 * (bx1 - bx0))):
                c = np.nonzero(P[:, x])[0]
                if len(c): topo_x.append(x); topo_y.append(c.min()); pe_y.append(c.max())
            out.append(dict(versao=rot, cor=nome_col, botao=nome, texto_x=(x0 + tx0, x0 + tx1), texto_y=(y0 + ty0, y0 + ty1),
                            texto_larg=tx1 - tx0, texto_alt=ty1 - ty0, ang_base=ang_base, ang_eixo_texto=eixo(Tp),
                            mancha_x=(x0 + bx0, x0 + bx1), mancha_y=(y0 + ys2.min(), y0 + ys2.max() + 1),
                            ang_eixo_mancha=eixo(P), ang_topo=reta(topo_x, topo_y), ang_pe=reta(topo_x, pe_y),
                            centro_texto=((x0 + tx0 + x0 + tx1) / 2, (y0 + ty0 + y0 + ty1) / 2),
                            centro_mancha=((x0 + bx0 + x0 + bx1) / 2, (y0 + ys2.min() + y0 + ys2.max() + 1) / 2)))
    return out


def main():
    linhas = ["versao\tcor\tbotao\ttexto_larg\ttexto_alt\tang_base\tang_eixo_texto\tmancha_x\tmancha_y\tang_eixo_mancha\tang_topo\tang_pe\tcentro_texto\tcentro_mancha"]
    for arg in sys.argv[2:]:
        rot, arq = arg.split("=", 1)
        for d in medir(arq, rot):
            linhas.append("\t".join(str(v) for v in (d["versao"], d["cor"], d["botao"], d["texto_larg"], d["texto_alt"], f"{d['ang_base']:+.1f}",
                                                    f"{d['ang_eixo_texto']:+.1f}", d["mancha_x"], d["mancha_y"], f"{d['ang_eixo_mancha']:+.1f}",
                                                    f"{d['ang_topo']:+.1f}", f"{d['ang_pe']:+.1f}", tuple(round(v, 1) for v in d["centro_texto"]),
                                                    tuple(round(v, 1) for v in d["centro_mancha"]))))
    open(sys.argv[1], "w").write("\n".join(linhas) + "\n")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()

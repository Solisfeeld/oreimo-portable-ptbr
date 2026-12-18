#!/usr/bin/env python3
"""Retomada 17/11 — os_icon.gim v5: "ESCOLHA" no tamanho do "SELECT" e "USAR?" no tamanho do "SET?" com o "?" do SET?.
Pedido do Mike (17/11) + referência dele (`_intermediarias/escolha/referencia_mike_17nov.png`, ampliação 3× da prévia do
lote 6: ESCOLHA com 6 linhas e ~26 px, USAR? com 7 linhas e ~21 px — o tamanho do SELECT / SET?).
  * base = v4 do disco (`recursos/d{d}_os_icon_v4.png`: ícones, círculos e o "USOU!!" editado pelo Mike intactos);
  * nas 4 plaquinhas (2× SELECT, 2× SET?), as linhas do rótulo voltam primeiro aos pixels do JP do PRÓPRIO disco;
  * ESCOLHA: glifos de pixel de 6 linhas × 3 px (o traço do SELECT; S/E/C/L copiam o desenho das letras JP), 1 px entre
    letras — = refazer_os_icon.G6 (a v1 do lote 6, a da referência);
  * USAR?: U/S/A/R em 7 linhas × 3 px (G7) e o "?" COPIADO pixel a pixel do SET? JP do disco (4 px × 7 linhas, com os tons
    intermediários, a plaquinha e a sombra dele), 1 px depois do R;
  * borda de 1 px em volta das letras na cor da plaquinha JP (laranja/verde do disco), sombra e cantos como a v3
    (refazer_os_icon com V3); centrado no centro do texto JP.
  os_icon_v5.py DISCO SAIDA.png"""
import glob
import sys
from pathlib import Path
import numpy as np
from PIL import Image

N = Path(__file__).resolve().parent.parent; E = N.parent
sys.path.insert(0, str(E / "scripts"))
import refazer_os_icon as r  # noqa: E402

ZONAS = (((31, 37), "ESCOLHA"), ((71, 77), "ESCOLHA"), ((110, 117), "USAR?"), ((150, 157), "USAR?"))
QX0, QX1 = 25, 30          # colunas do "?" do SET? no JP (glifo x25–28, borda x29, sombra x30) — iguais nos 2 discos
COR_TRANSP = (0, 0, 0, 0)


def plaquinha(out, J, t0, mask, x0, cor_de, cor_sombra):
    """desenha letras brancas + borda de 1 px (dilatação 3×3) na cor da plaquinha + sombra (1,1) + cantos (como a v3)"""
    h, w = mask.shape
    let = np.zeros((40, 40), bool); let[2:2 + h, x0:x0 + w] = mask
    cont = let.copy()
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            cont |= np.roll(np.roll(let, dy, 0), dx, 1)
    somb = np.roll(np.roll(cont, 1, 0), 1, 1) & ~cont
    viz4 = np.roll(let, 1, 0) | np.roll(let, -1, 0) | np.roll(let, 1, 1) | np.roll(let, -1, 1)
    fora_h = ~np.roll(cont, 1, 1) | ~np.roll(cont, -1, 1)
    fora_v = ~np.roll(cont, 1, 0) | ~np.roll(cont, -1, 0)
    canto = cont & ~let & ~viz4 & fora_h & fora_v
    ys_, xs_ = np.where(cont); ext = np.zeros_like(cont)
    for yy in (ys_.min(), ys_.max()):
        for xx in (xs_.min(), xs_.max()):
            ext[yy, xx] = True
    canto &= ext
    out[t0:t0 + h + 2, :40] = 0
    for yy in range(40):
        y = t0 - 2 + yy
        if y < t0 - 1 or y > t0 + h + 1: continue
        for xx in range(40):
            if let[yy, xx]:
                out[y, xx] = (255, 255, 255, 255)
            elif cont[yy, xx]:
                out[y, xx] = np.round(cor_de(y)).astype(np.uint8)
                if canto[yy, xx]: out[y, xx, 3] = 110
            elif somb[yy, xx] and out[y, xx, 3] == 0:
                out[y, xx] = np.round(cor_sombra).astype(np.uint8)
    return cont


def cores(J, t0, t1, b0, b1):
    cor_lin = {}
    for y in range(t0 - 1, t1 + 1):
        linha = J[y, :40].astype(int)
        fundo = (linha[:, 3] > 250) & (linha[:, :3].min(1) <= 150) & (linha[:, :3].max(1) > 120)
        if fundo.sum() >= 3: cor_lin[y] = np.median(linha[fundo], 0)
    ks = sorted(cor_lin)
    cor_de = lambda y: cor_lin[min(ks, key=lambda k: abs(k - y))]
    ult = max(y for y in range(b0, b1 + 3) if (J[y, 2:38, 3] > 0).sum() >= 6)
    som = J[ult, 2:38].astype(int); som = som[som[:, 3] > 0]
    return cor_de, np.median(som, 0)


def main(d, saida):
    J = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d{d}/jp/*__os_icon.gim.png"))[0]).convert("RGBA"))
    base = np.array(Image.open(N / f"recursos/d{d}_os_icon_v4.png").convert("RGBA"))
    out = base.copy()
    rel = []
    for (t0, t1), texto in ZONAS:
        out[t0 - 1:t1 + 3, :40] = J[t0 - 1:t1 + 3, :40]            # volta ao JP do disco nas linhas do rótulo
        mj = r.letras(J, t0, t1); ys, xs = np.where(mj)
        cx = (xs.min() + xs.max()) / 2
        cor_de, cor_sombra = cores(J, t0, t1, t0 - 1, t1 + 1)
        if texto == "ESCOLHA":
            m = r.mascara("ESCOLHA", r.G6)
            x0 = int(round(cx - (m.shape[1] - 1) / 2))
            plaquinha(out, J, t0, m, x0, cor_de, cor_sombra)
            rel.append(f"ESCOLHA linhas {t0}–{t0 + 5}: letras x {x0}–{x0 + m.shape[1] - 1} ({m.shape[1]} px × 6) · SELECT JP x {xs.min()}–{xs.max()} "
                       f"({xs.max() - xs.min() + 1} px × {ys.max() - ys.min() + 1})")
        else:
            m = r.mascara("USAR", r.G7)                              # U S A R
            larg = m.shape[1] + 1 + 4                                 # + 1 px + "?" (4 px)
            x0 = int(round(cx - (larg - 1) / 2))
            # máscara completa (USAR + espaço + bloco do "?" como letra cheia) só para a borda/sombra da parte USAR
            plaquinha(out, J, t0, m, x0, cor_de, cor_sombra)
            # "?" do SET?: colunas QX0..QX1 (glifo, borda, sombra) do JP, linhas t0-1..t1+1, deslocadas para depois do R
            dx = (x0 + m.shape[1] + 1) - QX0
            for y in range(t0 - 1, t1 + 2):
                for x in range(QX0, QX1 + 1):
                    px = J[y, x]
                    if px[3] == 0 and out[y, x + dx, 3] > 0:
                        continue                                      # não apaga a borda do R
                    out[y, x + dx] = px
            # a coluna entre R e "?" : borda (dilatação do R) — e a do "?" no JP (x24) só onde o R não alcança
            rel.append(f"USAR? linhas {t0}–{t1 - 1}: letras x {x0}–{x0 + larg - 1} ({larg} px × 7; '?' do SET? em x {QX0 + dx}–{QX0 + dx + 3}) · "
                       f"SET? JP x {xs.min()}–{xs.max()} ({xs.max() - xs.min() + 1} px × {ys.max() - ys.min() + 1})")
    print(Path(saida).name, "| cores:", len(np.unique(out.reshape(-1, 4), axis=0)), "| USOU!! (y ≥ 160) = v4:",
          bool((out[160:] == base[160:]).all()), "| fora das faixas dos rótulos = v4:",
          bool(all((out[a:b] == base[a:b]).all() for a, b in ((0, 30), (40, 70), (80, 109), (120, 149)))))
    for x in rel: print("  ", x)
    Image.fromarray(out, "RGBA").save(saida)


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2])
